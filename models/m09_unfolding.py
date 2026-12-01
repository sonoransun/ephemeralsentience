#!/usr/bin/env python3
"""m09 - Same function with and without loops; no function at all without nonlinearity.

CLAIM
A recurrent network that computes running parity can be "unfolded" into a loop-free
network which returns identical outputs for every input sequence up to a fixed
length T.  Input-output behaviour therefore cannot tell a looped causal structure
from a chain-like one.  A strictly linear system of either shape cannot compute
parity at all: for two or more fair bits the best affine predictor of their parity
is the constant 1/2, which is what one would guess without looking at the input.

MODEL
Threshold unit: output 1 if (weighted sum of its inputs) >= threshold, otherwise 0.

(a) Recurrent network: one input line x, two hidden units h1 and h2, and one state
    unit s whose output is also the network's output.
        h1 = [x + s >= 1]          OR(x, s)
        h2 = [x + s >= 2]          AND(x, s)
        s  = [h1 - h2 >= 1]        h1 AND NOT h2 = XOR(x, s)
    One time step: h1 and h2 read the current input bit and the state unit's output
    from the step before (the feedback connections s -> h1 and s -> h2); then s
    reads h1 and h2.  The state starts at 0, so after step t the state unit shows
    the parity of x_1 .. x_t:   s_t = XOR(s_(t-1), x_t),  s_0 = 0,  t = 1..T.
(b) Unfolded network for T steps: a fresh copy (h1,t), (h2,t), (s,t) of the three
    units for every step t, with the same weights and thresholds.  Each feedback
    connection becomes a connection from the previous step's copy (s,t-1); (s,0) is
    a constant 0 and (x,t) carries input bit t, so (s,t) is wired to (x,1) .. (x,t)
    only.  The network is evaluated in a single sweep along a topological order;
    nothing is fed back.
    Graphs: the nodes are the input lines, the initial-state node and the units,
    with one directed edge per connection.  A cycle is searched for by depth-first
    search, a topological order by Kahn's algorithm.
(c) Both networks are run on all 2^T input sequences and compared output by output,
    with each other and with the parity of the running count of ones computed
    directly.  Control: one connection is removed from the unfolded network.
(d) Linear baseline.  All 2^T bit sequences are equally likely.  The covariance of
    parity(x_1..x_T) with every bit x_i is enumerated, and the least-squares problem
        minimise  E[(c0 + c1 x1 + ... + cT xT - parity)^2]
    is solved from its normal equations.
(e) Linear twins (an addition to the four specified parts).  The same two wirings
    with the step removed (a unit outputs its weighted input sum minus its
    threshold) and arbitrary weights.  Any network of such units, looped or
    unfolded, outputs an affine function of its input bits, so the bound of (d)
    applies to it whatever its weights.

Conventions: bits are 0 or 1; time is counted in steps; there are no physical units.

EXACT AND APPROXIMATE
Nothing is approximated.  The threshold networks use integer arithmetic, parts (d)
and (e) use rational arithmetic (fractions.Fraction), and every comparison
enumerates all input sequences.  Floating point appears only where fractions are
converted for display or for the JSON output.  The linear twins are a seeded random
sample of weight sets: they illustrate the statement about linear networks, whose
general form rests on (d).

LIMITATIONS
The unfolded network reproduces the recurrent one for T steps only and needs three
more units for every further step.  Identical outputs do not say whether
consciousness depends on causal structure; that question stays open.  The units
are abstract 0/1 gates, not neurons.
The zero covariances of (d) are for fair bits.  With biased bits a linear predictor
does better than a constant; what holds for any input statistics is the failure of
superposition in (e): no affine function equals parity on every input.
Parts (d) and (e) are about outputs that are affine in the input bits themselves.
They put no limit on dynamics that is linear on a larger space: a probability
vector or a quantum state vector over all 2^T sequences evolves linearly, yet such
evolution can compute any function of the bits, parity included.  Nor do they say
how much nonlinearity a computation needs.

Runs in well under a second; no parameter had to be reduced.
"""

import argparse
import itertools
import json
import random
import sys
import textwrap
from fractions import Fraction

MODEL = "m09"
TITLE = "Same function with and without loops; no function at all without nonlinearity"
CLAIM = (
    "A recurrent network of threshold units that computes running parity can be unfolded "
    "into a loop-free network that gives identical outputs for every input sequence up to "
    "a fixed length, so input-output behaviour cannot tell a looped causal structure from "
    "a chain-like one. A strictly linear system of either shape cannot compute parity at "
    "all: for two or more fair bits its best prediction is the constant 1/2."
)

T_UNFOLD = 10          # steps unfolded in parts (b) and (c)
T_LEAST_SQUARES = 4    # bits in the least-squares problem of (d) and in the twins of (e)
N_LINEAR_TWINS = 200   # random linear networks tried in (e)
SEED = 9               # seeds the weights of the linear twins

# The recurrent parity network.  Each unit lists its threshold and its incoming
# connections {source: weight}; "x" is the input line and "s" the state unit.
PARITY_UNITS = {
    "h1": {"threshold": 1, "weights": {"x": 1, "s": 1}},     # OR(x, s)
    "h2": {"threshold": 2, "weights": {"x": 1, "s": 1}},     # AND(x, s)
    "s": {"threshold": 1, "weights": {"h1": 1, "h2": -1}},   # h1 AND NOT h2 = XOR(x, s)
}
# Within one time step the hidden units are updated first, then the state unit.
UPDATE_ORDER = ("h1", "h2", "s")
UNIT_ROLE = {"h1": "OR(x, s)", "h2": "AND(x, s)", "s": "h1 AND NOT h2 = XOR(x, s)"}

# Control for part (c): the unfolded network with this one connection removed.
CUT_SOURCE = ("s", 5)
CUT_TARGET = ("h1", 6)

EXAMPLE_INPUT = (1, 0, 1, 1, 0, 0, 1, 0, 1, 1)


# ----------------------------------------------------------------------------
# Units
# ----------------------------------------------------------------------------

def drive(unit, value):
    """Weighted sum of a unit's inputs minus its threshold."""
    total = sum(weight * value[source] for source, weight in unit["weights"].items())
    return total - unit["threshold"]


def threshold_response(drive_value):
    """Threshold unit: 1 when the weighted input sum reaches the threshold, else 0."""
    return 1 if drive_value >= 0 else 0


def linear_response(drive_value):
    """Linear unit: the same unit with the step removed."""
    return drive_value


# ----------------------------------------------------------------------------
# (a) Recurrent network
# ----------------------------------------------------------------------------

def recurrent_step(units, state, bit, response):
    """One time step of the looped network; returns the value of every node.

    The hidden units read the input bit and the state fed back from the step
    before; the state unit then reads the hidden units and replaces the state.
    """
    value = {"x": bit, "s": state}
    for name in UPDATE_ORDER:
        value[name] = response(drive(units[name], value))
    return value


def run_recurrent(units, bits, response):
    """Feed one bit per time step; return the state unit's output after every step."""
    state = 0
    outputs = []
    for bit in bits:
        state = recurrent_step(units, state, bit, response)["s"]
        outputs.append(state)
    return outputs


# ----------------------------------------------------------------------------
# (b) Unfolded network
# ----------------------------------------------------------------------------

def unfold(units, steps):
    """Loop-free copy of the recurrent network for a fixed number of steps.

    Unit (name, t) is the copy of unit `name` used at step t.  A connection from
    the state unit "s" was a feedback connection, so in the copy it comes from the
    previous step, (s, t-1); every other connection stays inside step t.
    """
    unfolded = {}
    for t in range(1, steps + 1):
        for name in UPDATE_ORDER:
            weights = {}
            for source, weight in units[name]["weights"].items():
                source_step = t - 1 if source == "s" else t
                weights[(source, source_step)] = weight
            unfolded[(name, t)] = {"threshold": units[name]["threshold"], "weights": weights}
    return unfolded


def run_feedforward(units, order, bits, response):
    """Evaluate a loop-free network in one sweep along a topological order.

    Source nodes are the input lines (x, t) and the initial state (s, 0) = 0.
    Returns the outputs of the state copies (s, 1) .. (s, T).
    """
    value = {("s", 0): 0}
    for t, bit in enumerate(bits, start=1):
        value[("x", t)] = bit
    for node in order:
        if node in units:
            value[node] = response(drive(units[node], value))
    return [value[("s", t)] for t in range(1, len(bits) + 1)]


# ----------------------------------------------------------------------------
# Directed graphs: cycle search and topological sort
# ----------------------------------------------------------------------------

def graph_of(units):
    """Directed graph of a network: one edge source -> target per connection."""
    edges = [(source, target) for target, unit in units.items() for source in unit["weights"]]
    nodes = sorted(set(units) | {source for source, _ in edges})
    return nodes, edges


def successors_of(nodes, edges):
    successors = {node: [] for node in nodes}
    for source, target in edges:
        successors[source].append(target)
    return successors


def find_cycle(nodes, edges):
    """Depth-first search for a directed cycle.

    Returns one cycle as a list of nodes [v0, v1, ..., v0], or None if there is none.
    """
    successors = successors_of(nodes, edges)
    status = {node: "unvisited" for node in nodes}
    path = []

    def visit(node):
        status[node] = "on path"
        path.append(node)
        for following in successors[node]:
            if status[following] == "on path":
                return path[path.index(following):] + [following]
            if status[following] == "unvisited":
                cycle = visit(following)
                if cycle:
                    return cycle
        path.pop()
        status[node] = "finished"
        return None

    for node in nodes:
        if status[node] == "unvisited":
            cycle = visit(node)
            if cycle:
                return cycle
    return None


def topological_order(nodes, edges):
    """Kahn's algorithm: keep removing a node that has no incoming edge left.

    Returns the nodes in the order removed.  Every edge then points forward, and
    the list contains all nodes exactly when the graph has no cycle.
    """
    successors = successors_of(nodes, edges)
    incoming = {node: 0 for node in nodes}
    for _, target in edges:
        incoming[target] += 1
    ready = [node for node in nodes if incoming[node] == 0]
    order = []
    while ready:
        node = ready.pop(0)
        order.append(node)
        for following in successors[node]:
            incoming[following] -= 1
            if incoming[following] == 0:
                ready.append(following)
    return order


def is_closed_walk(walk, edges):
    """True if the walk returns to its start and every step of it is an edge."""
    steps = list(zip(walk, walk[1:]))
    return len(steps) > 0 and walk[0] == walk[-1] and all(step in edges for step in steps)


def count_backward_edges(order, edges):
    """Edges whose source does not come before their target in the given order."""
    position = {node: index for index, node in enumerate(order)}
    return sum(1 for source, target in edges if position[source] >= position[target])


def longest_path(order, edges):
    """Number of edges on the longest directed path; `order` must be topological."""
    successors = successors_of(order, edges)
    length = {node: 0 for node in order}
    for node in order:
        for following in successors[node]:
            length[following] = max(length[following], length[node] + 1)
    return max(length.values())


def structure_of(units):
    """Size and loop structure of a network's directed graph."""
    nodes, edges = graph_of(units)
    order = topological_order(nodes, edges)
    sortable = len(order) == len(nodes)
    return {
        "nodes": len(nodes),
        "threshold_units": len(units),
        "edges": len(edges),
        "edge_list": edges,
        "cycle": find_cycle(nodes, edges),
        "nodes_placed": len(order),
        "backward_edges": count_backward_edges(order, edges) if sortable else None,
        "depth": longest_path(order, edges) if sortable else None,
    }


# ----------------------------------------------------------------------------
# (c) Exhaustive comparison
# ----------------------------------------------------------------------------

def all_sequences(steps):
    """Every bit sequence of the given length, as tuples of 0 and 1."""
    return list(itertools.product((0, 1), repeat=steps))


def running_parity(bits):
    """Direct definition, no network: parity of the number of ones seen so far."""
    ones = 0
    outputs = []
    for bit in bits:
        ones += bit
        outputs.append(ones % 2)
    return outputs


def recurrent_outputs(units, steps, response):
    """Output sequence of the recurrent network for every input sequence."""
    return {bits: run_recurrent(units, bits, response) for bits in all_sequences(steps)}


def unfolded_outputs(unfolded, steps, response):
    """Output sequence of an unfolded network for every input sequence.

    The single sweep needs an order of all nodes in which every edge points
    forward.  A network with a loop has none; its outputs are then reported as
    None, which never equals a real output.
    """
    nodes, edges = graph_of(unfolded)
    order = topological_order(nodes, edges)
    if len(order) < len(nodes) or count_backward_edges(order, edges) > 0:
        return {bits: [None] * steps for bits in all_sequences(steps)}
    return {
        bits: run_feedforward(unfolded, order, bits, response)
        for bits in all_sequences(steps)
    }


def compare(table_a, table_b):
    """Two tables of output sequences: (outputs compared, outputs that differ)."""
    compared = 0
    mismatches = 0
    for bits in table_a:
        for a, b in zip(table_a[bits], table_b[bits]):
            compared += 1
            if a != b:
                mismatches += 1
    return compared, mismatches


# ----------------------------------------------------------------------------
# (d) Linear baseline
# ----------------------------------------------------------------------------

def parity(bits):
    """Parity of the whole sequence: 1 if the number of ones is odd."""
    return sum(bits) % 2


def all_ones(bits):
    """AND of all the bits."""
    return 1 if sum(bits) == len(bits) else 0


def weighted_sum(bits):
    """x1 + 2 x2 + 3 x3 + ...: a function that is linear in the bits."""
    return sum(position * bit for position, bit in enumerate(bits, start=1))


def mean(values):
    """Average over equally likely cases, as an exact fraction."""
    return Fraction(sum(values), len(values))


def covariance(us, vs):
    """E[uv] - E[u] E[v] over equally likely cases."""
    return mean([u * v for u, v in zip(us, vs)]) - mean(us) * mean(vs)


def solve_exactly(matrix, right_side):
    """Solve matrix * unknowns = right_side by Gauss-Jordan elimination on fractions."""
    size = len(right_side)
    rows = [[Fraction(v) for v in matrix[i]] + [Fraction(right_side[i])] for i in range(size)]
    for col in range(size):
        candidates = [r for r in range(col, size) if rows[r][col] != 0]
        if not candidates:
            raise ValueError("singular system: the regressors are linearly dependent")
        pivot = candidates[0]
        rows[col], rows[pivot] = rows[pivot], rows[col]
        rows[col] = [v / rows[col][col] for v in rows[col]]
        for r in range(size):
            if r != col:
                factor = rows[r][col]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[col])]
    return [rows[i][size] for i in range(size)]


def best_affine_fit(steps, target):
    """Least-squares fit of target(bits) by c0 + c1 x1 + ... + cT xT.

    All 2^T bit sequences are equally likely.  Solves the normal equations
    (X^T X) c = X^T y exactly and returns (coefficients, mean squared error).
    """
    cases = all_sequences(steps)
    regressors = [(1,) + bits for bits in cases]
    targets = [target(bits) for bits in cases]
    size = steps + 1
    gram = [[sum(row[i] * row[j] for row in regressors) for j in range(size)] for i in range(size)]
    moments = [sum(row[i] * y for row, y in zip(regressors, targets)) for i in range(size)]
    coefficients = solve_exactly(gram, moments)
    errors = [
        y - sum(c * v for c, v in zip(coefficients, row))
        for row, y in zip(regressors, targets)
    ]
    return coefficients, mean([error * error for error in errors])


# ----------------------------------------------------------------------------
# (e) Linear twins
# ----------------------------------------------------------------------------

def random_linear_units(rng):
    """The wiring of the parity network with arbitrary weights and thresholds.

    Every number is a multiple of 1/8 between -1 and 1, drawn uniformly.
    """
    units = {}
    for name in UPDATE_ORDER:
        sources = PARITY_UNITS[name]["weights"]
        units[name] = {
            "threshold": Fraction(rng.randint(-8, 8), 8),
            "weights": {source: Fraction(rng.randint(-8, 8), 8) for source in sources},
        }
    return units


def superposition_violations(cases, outputs):
    """Sequences x on which f(x) differs from f(0) + sum_i x_i (f(e_i) - f(0)).

    e_i is the sequence whose only 1 is bit i.  The count is zero exactly when f
    is an affine function of the bits.
    """
    output_of = dict(zip(cases, outputs))
    steps = len(cases[0])
    at_zero = output_of[(0,) * steps]
    gains = []
    for i in range(steps):
        single_one = tuple(1 if j == i else 0 for j in range(steps))
        gains.append(output_of[single_one] - at_zero)
    violations = 0
    for bits in cases:
        predicted = at_zero + sum(gain * bit for gain, bit in zip(gains, bits))
        if output_of[bits] != predicted:
            violations += 1
    return violations


def summarise_network(units, steps, response):
    """One network, in both shapes, on all sequences; its last output against parity."""
    cases = all_sequences(steps)
    parities = [parity(bits) for bits in cases]
    recurrent = recurrent_outputs(units, steps, response)
    unfolded = unfolded_outputs(unfold(units, steps), steps, response)
    outputs_compared, differing_outputs = compare(recurrent, unfolded)
    final = [recurrent[bits][-1] for bits in cases]
    return {
        "outputs_compared": outputs_compared,
        "differing_outputs": differing_outputs,
        "superposition_violations": superposition_violations(cases, final),
        "covariance_with_parity": covariance(final, parities),
        "mean": mean(final),
        "variance": covariance(final, final),
        "mse": mean([(f - p) ** 2 for f, p in zip(final, parities)]),
    }


# ----------------------------------------------------------------------------
# The parts, each returning its raw results and its checks
# ----------------------------------------------------------------------------

def check(name, passed, detail):
    return {"name": name, "passed": bool(passed), "detail": detail}


def node_text(node):
    """'s' for a recurrent node, '(s,5)' for the copy of s used at step 5."""
    return node if isinstance(node, str) else "(%s,%d)" % node


def walk_text(walk):
    return " -> ".join(node_text(node) for node in walk) if walk else "none"


def step_truth_table():
    """One step of the recurrent network for each state s and input bit x."""
    rows = []
    for state in (0, 1):
        for bit in (0, 1):
            value = recurrent_step(PARITY_UNITS, state, bit, threshold_response)
            rows.append({"s": state, "x": bit, "h1": value["h1"], "h2": value["h2"],
                         "s_next": value["s"]})
    return rows


def size_of(item):
    """(nodes, threshold units, edges, depth) of a network described by structure_of."""
    return (item["nodes"], item["threshold_units"], item["edges"], item["depth"])


def expected_unfolded_size(steps):
    """Every step brings 1 input line, 3 units and 6 connections, and adds a hidden unit
    and a state unit to the longest path; one more node holds the initial state."""
    return (4 * steps + 1, 3 * steps, 6 * steps, 2 * steps)


def part_structure():
    """Parts (a) and (b): one recurrent step, then the two directed graphs."""
    truth_table = step_truth_table()
    next_state = {(row["s"], row["x"]): row["s_next"] for row in truth_table}
    xor = {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}

    recurrent = structure_of(PARITY_UNITS)
    by_length = [structure_of(unfold(PARITY_UNITS, steps)) for steps in range(1, T_UNFOLD + 1)]
    unfolded = by_length[T_UNFOLD - 1]

    cycle = recurrent["cycle"]
    cycle_edges = len(cycle) - 1 if cycle else 0
    cycle_is_real = bool(cycle) and is_closed_walk(cycle, recurrent["edge_list"])
    lengths_as_expected = sum(
        1
        for steps, item in enumerate(by_length, start=1)
        if size_of(item) == expected_unfolded_size(steps)
    )
    T = T_UNFOLD

    checks = [
        check("(a) one step of the recurrent network is XOR(s, x)",
              next_state == xor,
              f"s_next for (s, x) = (0,0), (0,1), (1,0), (1,1): "
              f"{[next_state.get(case) for case in sorted(xor)]} (expected [0, 1, 1, 0])"),
        check("(a) recurrent graph contains a directed cycle (depth-first search)",
              (cycle_is_real, cycle_edges) == (True, 2),
              f"cycle found: {walk_text(cycle)}, {cycle_edges} edges (expected 2: state unit "
              f"-> hidden unit -> state unit); every step is a listed connection: "
              f"{cycle_is_real}"),
        check("(a) recurrent graph has no topological order (Kahn's algorithm)",
              recurrent["nodes_placed"] == 1,
              f"placed {recurrent['nodes_placed']} of {recurrent['nodes']} nodes (expected 1: "
              "only the input line has no incoming edge)"),
        check("(b) unfolded graph is acyclic: topological sort succeeds",
              (unfolded["nodes_placed"], unfolded["backward_edges"]) == (unfolded["nodes"], 0),
              f"placed {unfolded['nodes_placed']} of {unfolded['nodes']} nodes; edges pointing "
              f"backward in that order: {unfolded['backward_edges']} of {unfolded['edges']} "
              "(expected 0)"),
        check("(b) unfolded graph: depth-first search finds no cycle",
              unfolded["cycle"] is None,
              f"cycle found: {walk_text(unfolded['cycle'])} (expected none)"),
        check("(b) network sizes follow the unfolding rule",
              (size_of(recurrent), size_of(unfolded), lengths_as_expected)
              == ((4, 3, 6, None), expected_unfolded_size(T), T),
              f"(nodes, units, edges, depth): recurrent {size_of(recurrent)} (expected (4, 3, "
              f"6, None)); unfolded T = {T} {size_of(unfolded)} (expected "
              f"{expected_unfolded_size(T)}); rule (4T+1, 3T, 6T, 2T) holds for "
              f"{lengths_as_expected} of {T} lengths"),
    ]
    results = {
        "truth_table": truth_table,
        "recurrent": recurrent,
        "unfolded": unfolded,
        "by_length": by_length,
    }
    return results, checks


def part_comparison():
    """Part (c): the two shapes compared output by output on every input sequence."""
    T = T_UNFOLD
    cases = all_sequences(T)
    recurrent = recurrent_outputs(PARITY_UNITS, T, threshold_response)
    unfolded = unfolded_outputs(unfold(PARITY_UNITS, T), T, threshold_response)
    direct = {bits: running_parity(bits) for bits in cases}
    damaged = unfold(PARITY_UNITS, T)
    damaged[CUT_TARGET]["weights"].pop(CUT_SOURCE, None)
    cut = unfolded_outputs(damaged, T, threshold_response)

    # Each entry is (output bits compared, output bits that differ).
    recurrent_vs_unfolded = compare(recurrent, unfolded)
    recurrent_vs_direct = compare(recurrent, direct)
    unfolded_vs_direct = compare(unfolded, direct)
    recurrent_vs_cut = compare(recurrent, cut)

    output_bits = 2 ** T * T
    # Without the connection, step 6 computes x AND NOT s instead of XOR(x, s).  The
    # two differ only for (s, x) = (1, 0), a quarter of all sequences, and the wrong
    # state then flips every output from step 6 to step T.
    cut_sequences = 2 ** T // 4
    cut_steps = T - CUT_SOURCE[1]
    cut_expected = cut_sequences * cut_steps

    checks = [
        check(f"(c) recurrent and unfolded outputs identical on all 2^{T} sequences",
              recurrent_vs_unfolded == (output_bits, 0),
              f"mismatching output bits: {recurrent_vs_unfolded[1]} of "
              f"{recurrent_vs_unfolded[0]} compared (expected 0 of 2^{T} sequences x {T} "
              f"steps = {output_bits})"),
        check("(c) both networks equal the running parity computed directly",
              (recurrent_vs_direct, unfolded_vs_direct) == ((output_bits, 0), (output_bits, 0)),
              f"recurrent vs count of ones mod 2: {recurrent_vs_direct[1]} mismatches in "
              f"{recurrent_vs_direct[0]}; unfolded vs count of ones mod 2: "
              f"{unfolded_vs_direct[1]} mismatches in {unfolded_vs_direct[0]} (expected 0 in "
              f"{output_bits} each)"),
        check("(c) control: the comparison detects one cut connection",
              recurrent_vs_cut == (output_bits, cut_expected),
              f"removing {node_text(CUT_SOURCE)} -> {node_text(CUT_TARGET)} from the unfolded "
              f"network gives {recurrent_vs_cut[1]} mismatching output bits in "
              f"{recurrent_vs_cut[0]} (expected {cut_sequences} sequences x {cut_steps} steps "
              f"= {cut_expected})"),
    ]
    results = {
        "sequences": len(cases),
        "recurrent_vs_unfolded": recurrent_vs_unfolded,
        "recurrent_vs_direct": recurrent_vs_direct,
        "unfolded_vs_direct": unfolded_vs_direct,
        "recurrent_vs_cut": recurrent_vs_cut,
        "cut_expected": cut_expected,
        "example": {
            "input": list(EXAMPLE_INPUT),
            "recurrent": recurrent[EXAMPLE_INPUT],
            "unfolded": unfolded[EXAMPLE_INPUT],
            "direct": direct[EXAMPLE_INPUT],
        },
    }
    return results, checks


def fit_summary(label, steps, target, expected):
    """Least-squares fit of one target, next to the values expected analytically.

    `expected` lists the coefficients, the mean squared error, the variance of the
    target and the fraction of that variance the fit explains.
    """
    values = [target(bits) for bits in all_sequences(steps)]
    coefficients, mse = best_affine_fit(steps, target)
    variance = covariance(values, values)
    fit = {
        "coefficients": coefficients,
        "mse": mse,
        "variance": variance,
        "explained": 1 - mse / variance,
    }

    def listed(values):
        return "[" + ", ".join(str(value) for value in values) + "]"

    detail = (
        f"coefficients {listed(coefficients)} (expected {listed(expected['coefficients'])}); "
        f"MSE {mse} (expected {expected['mse']}); variance {variance} (expected "
        f"{expected['variance']}); explained {fit['explained']} (expected "
        f"{expected['explained']})"
    )
    return dict(fit, label=label, as_expected=fit == expected, detail=detail)


def parity_against_single_bits(steps):
    """Covariances of parity with each bit, and the best affine predictor, for one length."""
    cases = all_sequences(steps)
    parities = [parity(bits) for bits in cases]
    covariances = [covariance(parities, [bits[i] for bits in cases]) for i in range(steps)]
    coefficients, mse = best_affine_fit(steps, parity)
    return {
        "T": steps,
        "sequences": len(cases),
        "max_abs_covariance": max(abs(c) for c in covariances),
        "intercept": coefficients[0],
        "max_abs_slope": max(abs(c) for c in coefficients[1:]),
        "mse": mse,
        "variance": covariance(parities, parities),
    }


def least_squares_fits(T):
    """Fits of parity and of two control targets at T bits, with analytic expectations.

    The bits are independent with mean 1/2 and variance 1/4, so
        slope_i = 4 cov(target, x_i),   c0 = E[target] - sum_i slope_i / 2,
        MSE = var(target) - sum_i slope_i cov(target, x_i),   explained = 1 - MSE / var.
    parity (T >= 2): every covariance is 0, var = 1/4
        -> c0 = 1/2, slopes 0, MSE 1/4, explained 0
    AND: E = 2^-T, cov = 2^-(T+1), var = (2^T - 1)/4^T, slope = 2/2^T
        -> c0 = (1 - T)/2^T, MSE = (2^T - 1 - T)/4^T, explained T/(2^T - 1)
    weighted sum x1 + 2 x2 + ... + T xT: already affine, var = (1 + 4 + ... + T^2)/4
        -> c0 = 0, slopes 1..T, MSE 0, explained 1
    """
    parity_fit = fit_summary("parity", T, parity, {
        "coefficients": [Fraction(1, 2)] + [Fraction(0)] * T,
        "mse": Fraction(1, 4),
        "variance": Fraction(1, 4),
        "explained": Fraction(0),
    })
    and_fit = fit_summary("AND of all bits (control)", T, all_ones, {
        "coefficients": [Fraction(1 - T, 2 ** T)] + [Fraction(2, 2 ** T)] * T,
        "mse": Fraction(2 ** T - 1 - T, 4 ** T),
        "variance": Fraction(2 ** T - 1, 4 ** T),
        "explained": Fraction(T, 2 ** T - 1),
    })
    sum_fit = fit_summary("x1 + 2 x2 + ... + T xT (control)", T, weighted_sum, {
        "coefficients": [Fraction(0)] + [Fraction(i) for i in range(1, T + 1)],
        "mse": Fraction(0),
        "variance": Fraction(sum(i * i for i in range(1, T + 1)), 4),
        "explained": Fraction(1),
    })
    return [parity_fit, and_fit, sum_fit]


def part_baseline():
    """Part (d): covariance of parity with single bits, and the best affine predictor."""
    by_length = [parity_against_single_bits(steps) for steps in range(1, T_UNFOLD + 1)]
    single_bit = by_length[0]
    several_bits = [row for row in by_length if row["T"] >= 2]
    covariances_checked = sum(row["T"] for row in several_bits)
    largest_covariance = max(row["max_abs_covariance"] for row in several_bits)
    constant_fits = sum(
        1
        for row in several_bits
        if (row["intercept"], row["max_abs_slope"], row["mse"], row["variance"])
        == (Fraction(1, 2), 0, Fraction(1, 4), Fraction(1, 4))
    )
    # The lengths 2..T have 2 + 3 + ... + T = T (T + 1) / 2 - 1 (length, bit) pairs.
    pairs_expected = T_UNFOLD * (T_UNFOLD + 1) // 2 - 1
    lengths_expected = T_UNFOLD - 1
    T = T_LEAST_SQUARES
    parity_fit, and_fit, sum_fit = least_squares_fits(T)

    checks = [
        check(f"(d) parity is uncorrelated with every single bit, T = 2..{T_UNFOLD}",
              (largest_covariance, covariances_checked) == (0, pairs_expected),
              f"largest |cov(parity, x_i)| over {covariances_checked} (T, i) pairs: "
              f"{largest_covariance} (expected exactly 0 over {pairs_expected} pairs)"),
        check("(d) control: for T = 1 the parity is the bit itself",
              (single_bit["T"], single_bit["max_abs_covariance"], single_bit["intercept"],
               single_bit["max_abs_slope"], single_bit["mse"]) == (1, Fraction(1, 4), 0, 1, 0),
              f"cov(parity, x_1) = {single_bit['max_abs_covariance']} (expected 1/4); best "
              f"affine predictor {single_bit['intercept']} + {single_bit['max_abs_slope']} x_1 "
              f"with MSE {single_bit['mse']} (expected 0 + 1 x_1, MSE 0)"),
        check(f"(d) least squares at T = {T}: the best affine predictor is the constant 1/2",
              parity_fit["as_expected"], parity_fit["detail"]),
        check(f"(d) least squares for every T = 2..{T_UNFOLD}: constant 1/2, MSE 1/4",
              constant_fits == lengths_expected,
              f"{constant_fits} of {len(several_bits)} lengths give c0 = 1/2, all slopes 0 "
              f"and MSE = var(parity) = 1/4 (expected {lengths_expected} of "
              f"{lengths_expected})"),
        check("(d) control: least squares finds the linear part of AND",
              and_fit["as_expected"], and_fit["detail"]),
        check("(d) control: least squares recovers a linear function exactly",
              sum_fit["as_expected"], sum_fit["detail"]),
    ]
    results = {"by_length": by_length, "fits": [parity_fit, and_fit, sum_fit]}
    return results, checks


def part_linear_twins(least_squares_mse):
    """Part (e): the same two wirings with linear units and random weights."""
    steps = T_LEAST_SQUARES
    rng = random.Random(SEED)
    twins = [
        summarise_network(random_linear_units(rng), steps, linear_response)
        for _ in range(N_LINEAR_TWINS)
    ]
    threshold = summarise_network(PARITY_UNITS, steps, threshold_response)

    outputs_compared = sum(twin["outputs_compared"] for twin in twins)
    differing_outputs = sum(twin["differing_outputs"] for twin in twins)
    outputs_expected = N_LINEAR_TWINS * 2 ** steps * steps
    most_violations = max(twin["superposition_violations"] for twin in twins)
    # Superposition would predict the count of ones; parity equals the count only
    # for sequences with no 1 or a single 1.
    violations_expected = 2 ** steps - 1 - steps
    largest_covariance = max(abs(twin["covariance_with_parity"]) for twin in twins)
    # With p the parity (mean 1/2, variance 1/4) and f an output uncorrelated with it,
    #   E[(f - p)^2] = var(p) + var(f) + (E[f] - E[p])^2 = 1/4 + var(f) + (E[f] - 1/2)^2:
    # whatever a linear network does with its input only adds error.
    only_adding_error = sum(
        1
        for twin in twins
        if twin["mse"] == Fraction(1, 4) + twin["variance"] + (twin["mean"] - Fraction(1, 2)) ** 2
    )
    below_bound = sum(1 for twin in twins if twin["mse"] < least_squares_mse)
    smallest_mse = min(twin["mse"] for twin in twins)

    checks = [
        check("(e) linear twins: recurrent and unfolded shapes give identical outputs",
              (differing_outputs, outputs_compared) == (0, outputs_expected),
              f"differing outputs: {differing_outputs} of {outputs_compared} compared "
              f"(expected 0 of {N_LINEAR_TWINS} networks x {2 ** steps} sequences x {steps} "
              f"steps = {outputs_expected})"),
        check("(e) linear twins obey superposition; the threshold network does not",
              (most_violations, threshold["superposition_violations"])
              == (0, violations_expected),
              f"inputs violating superposition: at most {most_violations} of {2 ** steps} in "
              f"any twin (expected 0); threshold network: "
              f"{threshold['superposition_violations']} of {2 ** steps} (expected 2^{steps} "
              f"- 1 - {steps} = {violations_expected})"),
        check("(e) linear twins are uncorrelated with parity; the threshold network is not",
              (largest_covariance, threshold["covariance_with_parity"]) == (0, Fraction(1, 4)),
              f"largest |cov(output, parity)| over {N_LINEAR_TWINS} twins: "
              f"{largest_covariance} (expected exactly 0); threshold network: "
              f"{threshold['covariance_with_parity']} (expected 1/4, the variance of parity)"),
        check("(e) no linear twin beats the least-squares bound of (d)",
              (only_adding_error, below_bound, threshold["mse"]) == (N_LINEAR_TWINS, 0, 0),
              f"twins with MSE = 1/4 + var(output) + (mean(output) - 1/2)^2: "
              f"{only_adding_error} of {N_LINEAR_TWINS} (expected all); twins below the bound "
              f"{least_squares_mse}: {below_bound} (expected 0), the smallest MSE being "
              f"{float(smallest_mse):.6f}; threshold network: MSE {threshold['mse']} "
              "(expected 0)"),
    ]
    results = {
        "steps": steps,
        "outputs_compared": outputs_compared,
        "differing_outputs": differing_outputs,
        "most_violations": most_violations,
        "largest_covariance": largest_covariance,
        "below_bound": below_bound,
        "smallest_mse": smallest_mse,
        "mse_values": sorted(twin["mse"] for twin in twins),
        "threshold": threshold,
    }
    return results, checks


def run_all_parts():
    structure, structure_checks = part_structure()
    comparison, comparison_checks = part_comparison()
    baseline, baseline_checks = part_baseline()
    twins, twin_checks = part_linear_twins(baseline["fits"][0]["mse"])
    checks = structure_checks + comparison_checks + baseline_checks + twin_checks
    return {
        "structure": structure,
        "comparison": comparison,
        "baseline": baseline,
        "twins": twins,
        "checks": checks,
        "all_passed": all(item["passed"] for item in checks),
    }


# ----------------------------------------------------------------------------
# Output
# ----------------------------------------------------------------------------

def table(rows, alignment):
    """Fixed-width table lines.  rows[0] is the header; alignment gives '<' or '>' per column."""
    cells = [[str(cell) for cell in row] for row in rows]
    widths = [max(len(row[i]) for row in cells) for i in range(len(alignment))]
    lines = []
    for row in cells:
        padded = [
            cell.ljust(width) if side == "<" else cell.rjust(width)
            for cell, width, side in zip(row, widths, alignment)
        ]
        lines.append(("  " + "  ".join(padded)).rstrip())
    return lines


def wrapped(text, indent=""):
    return textwrap.fill(text, width=88, initial_indent=indent, subsequent_indent=indent,
                         break_on_hyphens=False)


def bits_text(bits):
    return " ".join(str(bit) for bit in bits)


def parameter_lines():
    lines = [
        "Parameters",
        f"  unfolding length T        {T_UNFOLD} steps, 2^{T_UNFOLD} = {2 ** T_UNFOLD} "
        "input sequences",
        "  threshold unit            output 1 if weighted input sum >= threshold, else 0",
    ]
    for name in UPDATE_ORDER:
        unit = PARITY_UNITS[name]
        weights = ", ".join(f"{source}: {weight:+d}" for source, weight in unit["weights"].items())
        kind = "state unit" if name == "s" else "hidden unit"
        lines.append(f"  {kind + ' ' + name:<24}  weights {weights}; threshold "
                     f"{unit['threshold']}   [{UNIT_ROLE[name]}]")
    lines += [
        "  initial state             s = 0",
        f"  control: connection cut   {node_text(CUT_SOURCE)} -> {node_text(CUT_TARGET)} "
        "removed from the unfolded network",
        f"  least-squares length      {T_LEAST_SQUARES} bits, all {2 ** T_LEAST_SQUARES} "
        "sequences equally likely",
        f"  linear twins              {N_LINEAR_TWINS} weight sets, multiples of 1/8 in "
        f"[-1, 1], seed {SEED}",
    ]
    return lines


def structure_lines(structure):
    lines = ["(a) One step of the recurrent network"]
    rows = [("s", "x", "h1", "h2", "s_next", "XOR(s, x)")]
    for row in structure["truth_table"]:
        rows.append((row["s"], row["x"], row["h1"], row["h2"], row["s_next"],
                     row["s"] ^ row["x"]))
    lines += table(rows, ">>>>>>")
    lines += ["", "(a), (b) Causal structure of the two networks"]
    rows = [("network", "nodes", "threshold units", "edges", "cycle (depth-first search)",
             "topological sort", "depth")]
    for label in ("recurrent", "unfolded"):
        item = structure[label]
        sortable = item["nodes_placed"] == item["nodes"]
        rows.append((
            label, item["nodes"], item["threshold_units"], item["edges"],
            walk_text(item["cycle"]),
            f"{'succeeds' if sortable else 'fails'}, {item['nodes_placed']} of "
            f"{item['nodes']} placed",
            item["depth"] if sortable else "-",
        ))
    lines += table(rows, "<>>><<>")
    lines += [
        f"  Unfolded nodes: {T_UNFOLD} input lines (x,t), the initial state (s,0) = 0 and "
        f"{structure['unfolded']['threshold_units']} threshold units.",
        "  Depth = edges on the longest directed path (first input to last output).",
    ]
    return lines


def comparison_lines(comparison):
    example = comparison["example"]
    lines = [f"(c) Outputs compared on all 2^{T_UNFOLD} = {comparison['sequences']} input "
             f"sequences, {T_UNFOLD} output bits each"]
    lines += table([
        ("pair compared", "output bits", "mismatches"),
        ("recurrent vs unfolded",) + comparison["recurrent_vs_unfolded"],
        ("recurrent vs running parity computed directly",) + comparison["recurrent_vs_direct"],
        ("unfolded vs running parity computed directly",) + comparison["unfolded_vs_direct"],
        ("recurrent vs unfolded with one connection cut (control)",)
        + comparison["recurrent_vs_cut"],
    ], "<>>")
    lines += [
        "",
        f"  example input       {bits_text(example['input'])}",
        f"  recurrent output    {bits_text(example['recurrent'])}",
        f"  unfolded output     {bits_text(example['unfolded'])}",
        f"  running parity      {bits_text(example['direct'])}",
    ]
    return lines


def baseline_lines(baseline):
    lines = ["(d) Linear baseline: best predictor c0 + c1 x1 + ... + cT xT of the parity of "
             "T fair bits"]
    rows = [("T", "sequences", "max |cov(parity, x_i)|", "c0", "max |c_i|", "MSE",
             "var(parity)")]
    for row in baseline["by_length"]:
        rows.append((row["T"], row["sequences"], row["max_abs_covariance"], row["intercept"],
                     row["max_abs_slope"], row["mse"], row["variance"]))
    lines += table(rows, ">>>>>>>")
    lines += [
        "  T = 1 is the control: the parity of one bit is the bit itself, which is linear.",
        "",
        f"  Least squares at T = {T_LEAST_SQUARES}, solved exactly "
        "(explained = 1 - MSE / variance of the target)",
    ]
    slope_names = tuple(f"c{i}" for i in range(1, T_LEAST_SQUARES + 1))
    rows = [("target", "c0") + slope_names + ("MSE", "variance", "explained")]
    for fit in baseline["fits"]:
        rows.append((fit["label"],) + tuple(fit["coefficients"])
                    + (fit["mse"], fit["variance"], fit["explained"]))
    lines += table(rows, "<" + ">" * (T_LEAST_SQUARES + 4))
    return lines


def twin_lines(twins, bound):
    threshold = twins["threshold"]
    inputs = 2 ** twins["steps"]
    lines = [
        f"(e) Linear twins at T = {twins['steps']}: the same two wirings with the step removed",
        "    (unit output = weighted input sum - threshold), random weights and thresholds",
    ]
    lines += table([
        ("quantity", f"linear twins ({N_LINEAR_TWINS})", "threshold network"),
        ("recurrent vs unfolded: differing outputs",
         f"{twins['differing_outputs']} of {twins['outputs_compared']}",
         f"{threshold['differing_outputs']} of {threshold['outputs_compared']}"),
        ("inputs violating superposition (worst twin)",
         f"{twins['most_violations']} of {inputs}",
         f"{threshold['superposition_violations']} of {inputs}"),
        ("largest |cov(final output, parity)|",
         twins["largest_covariance"], threshold["covariance_with_parity"]),
        ("smallest MSE against parity",
         f"{float(twins['smallest_mse']):.6f}", threshold["mse"]),
    ], "<>>")
    lines.append(f"  Bound from (d): no affine function of the input has MSE below {bound}; "
                 f"twins below it: {twins['below_bound']}.")
    return lines


def format_report(raw):
    lines = [f"{MODEL}  {TITLE}", "", wrapped(CLAIM), ""]
    lines += parameter_lines() + [""]
    lines += structure_lines(raw["structure"]) + [""]
    lines += comparison_lines(raw["comparison"]) + [""]
    lines += baseline_lines(raw["baseline"]) + [""]
    lines += twin_lines(raw["twins"], raw["baseline"]["fits"][0]["mse"]) + [""]

    lines.append("Checks")
    for item in raw["checks"]:
        lines.append(f"  {'PASS' if item['passed'] else 'FAIL'}  {item['name']}")
        lines.append(wrapped(item["detail"], indent="        "))
    passed = sum(1 for item in raw["checks"] if item["passed"])
    lines += [f"  {passed} of {len(raw['checks'])} checks passed.", ""]

    lines += [
        "What this does not show",
        "  - Whether consciousness depends on causal structure: the disputed question the "
        "write-up discusses.",
        f"  - Equivalence for unbounded time: the unfolded copy ends at step {T_UNFOLD}; "
        "the loop runs on any length.",
        "  - A limit on dynamics that is linear on a larger space: a probability or quantum "
        "state vector over",
        "    all 2^T sequences evolves linearly yet can compute parity; (d), (e) bound maps "
        "affine in the bits.",
    ]
    return "\n".join(lines)


def floats(values):
    return [float(value) for value in values]


def json_params():
    return {
        "T": T_UNFOLD,
        "units": PARITY_UNITS,
        "update_order": list(UPDATE_ORDER),
        "initial_state": 0,
        "cut_connection": [node_text(CUT_SOURCE), node_text(CUT_TARGET)],
        "least_squares_T": T_LEAST_SQUARES,
        "covariance_T_range": [2, T_UNFOLD],
        "linear_twins": N_LINEAR_TWINS,
        "linear_twin_weights": "multiples of 1/8 in [-1, 1]",
        "seed": SEED,
    }


def json_results(raw):
    """Headline scalars; exact fractions become floats."""
    recurrent = raw["structure"]["recurrent"]
    unfolded = raw["structure"]["unfolded"]
    comparison = raw["comparison"]
    by_length = raw["baseline"]["by_length"]
    parity_fit, and_fit, sum_fit = raw["baseline"]["fits"]
    twins = raw["twins"]
    threshold = twins["threshold"]
    return {
        "recurrent_nodes": recurrent["nodes"],
        "recurrent_threshold_units": recurrent["threshold_units"],
        "recurrent_edges": recurrent["edges"],
        "recurrent_has_cycle": recurrent["cycle"] is not None,
        "recurrent_cycle": walk_text(recurrent["cycle"]),
        "unfolded_nodes": unfolded["nodes"],
        "unfolded_threshold_units": unfolded["threshold_units"],
        "unfolded_edges": unfolded["edges"],
        "unfolded_has_cycle": unfolded["cycle"] is not None,
        "unfolded_depth": unfolded["depth"],
        "sequences_compared": comparison["sequences"],
        "output_bits_compared": comparison["recurrent_vs_unfolded"][0],
        "mismatches_recurrent_vs_unfolded": comparison["recurrent_vs_unfolded"][1],
        "mismatches_recurrent_vs_direct_parity": comparison["recurrent_vs_direct"][1],
        "mismatches_unfolded_vs_direct_parity": comparison["unfolded_vs_direct"][1],
        "mismatches_with_one_connection_cut": comparison["recurrent_vs_cut"][1],
        "mismatches_with_one_connection_cut_expected": comparison["cut_expected"],
        "max_abs_covariance_parity_bit": float(
            max(row["max_abs_covariance"] for row in by_length[1:])
        ),
        "covariance_parity_bit_T1": float(by_length[0]["max_abs_covariance"]),
        "least_squares_coefficients": floats(parity_fit["coefficients"]),
        "least_squares_mse": float(parity_fit["mse"]),
        "parity_variance": float(parity_fit["variance"]),
        "parity_variance_explained": float(parity_fit["explained"]),
        "control_and_coefficients": floats(and_fit["coefficients"]),
        "control_and_mse": float(and_fit["mse"]),
        "control_and_variance_explained": float(and_fit["explained"]),
        "control_weighted_sum_coefficients": floats(sum_fit["coefficients"]),
        "control_weighted_sum_mse": float(sum_fit["mse"]),
        "linear_twins_differing_outputs": twins["differing_outputs"],
        "linear_twins_outputs_compared": twins["outputs_compared"],
        "linear_twins_most_superposition_violations": twins["most_violations"],
        "linear_twins_max_abs_covariance_with_parity": float(twins["largest_covariance"]),
        "linear_twins_below_least_squares_bound": twins["below_bound"],
        "linear_twins_smallest_mse": float(twins["smallest_mse"]),
        "threshold_network_superposition_violations": threshold["superposition_violations"],
        "threshold_network_covariance_with_parity": float(threshold["covariance_with_parity"]),
        "threshold_network_mse": float(threshold["mse"]),
    }


def json_series(raw):
    """Arrays for plotting: against the length T, along the example, and the two graphs."""
    structure = raw["structure"]
    by_length = raw["baseline"]["by_length"]
    example = raw["comparison"]["example"]

    def edge_names(item):
        return [[node_text(source), node_text(target)] for source, target in item["edge_list"]]

    return {
        "T": [row["T"] for row in by_length],
        "sequences": [row["sequences"] for row in by_length],
        "recurrent_threshold_units": [structure["recurrent"]["threshold_units"]] * len(by_length),
        "unfolded_threshold_units": [item["threshold_units"] for item in structure["by_length"]],
        "unfolded_edges": [item["edges"] for item in structure["by_length"]],
        "unfolded_depth": [item["depth"] for item in structure["by_length"]],
        "max_abs_covariance_parity_bit": floats(row["max_abs_covariance"] for row in by_length),
        "best_affine_intercept": floats(row["intercept"] for row in by_length),
        "best_affine_mse": floats(row["mse"] for row in by_length),
        "parity_variance": floats(row["variance"] for row in by_length),
        "step": list(range(1, len(EXAMPLE_INPUT) + 1)),
        "example_input": example["input"],
        "example_recurrent_output": example["recurrent"],
        "example_unfolded_output": example["unfolded"],
        "example_running_parity": example["direct"],
        "linear_twin_mse_sorted": floats(raw["twins"]["mse_values"]),
        "recurrent_graph_edges": edge_names(structure["recurrent"]),
        "unfolded_graph_edges": edge_names(structure["unfolded"]),
    }


def as_json(raw):
    return {
        "model": MODEL,
        "title": TITLE,
        "claim": CLAIM,
        "params": json_params(),
        "results": json_results(raw),
        "series": json_series(raw),
        "checks": raw["checks"],
        "all_passed": raw["all_passed"],
    }


def main():
    parser = argparse.ArgumentParser(description=f"{MODEL}: {TITLE}")
    parser.add_argument("--json", action="store_true",
                        help="print one JSON object instead of the report")
    arguments = parser.parse_args()
    raw = run_all_parts()
    if arguments.json:
        print(json.dumps(as_json(raw), indent=2))
    else:
        print(format_report(raw))
    sys.exit(0 if raw["all_passed"] else 1)


if __name__ == "__main__":
    main()
