/* EphemeralSentience: small reading aids, all optional.
 *
 * Every page reads correctly and completely without this script; it only decorates what the Markdown already says,
 * and it never hides or folds any of it.
 *   1. Status labels   bold "Established", "Supported", "Contested", "Speculative" and
 *                      "Project inference" become colored labels (the word stays).
 *   2. Reading order   the closing "Previous: ... · Next: ..." line becomes cards, with the main line's next stop.
 *   3. Figures         a figure opens large; a line under it offers that and the figure's description as text.
 *   4. Reading depth   a section marked as technical detail gets a way past it and a tag in the contents list.
 *   5. Claims          on the "In brief" line, a count of the page's main claims by status label, from its own table.
 *   (codes)            a code such as L1 or E4 in running text links to the glossary's tables of codes, and
 *                      its preview gives the code's name and meaning.
 *   6. On this page    on wide screens the page's contents list moves to a rail that follows the reader; on
 *                      narrow screens it is folded under a "Contents" line.
 *   7. Progress        a thin line shows how far down a long page the reader is.
 *   8. Previews        hovering, focusing or (on a touch screen) tapping a citation, a glossary term or a
 *                      toy-model link shows the entry it points to, fetched once from that page.
 *   9. Color scheme    a switch in the page header: follow the device, or light, or dark.
 * No dependencies and no tracking. One thing is remembered, in this browser only: a color scheme the reader chose.
 */
(function () {
  "use strict";

  var STATUS = {
    "Established": "established",
    "Supported": "supported",
    "Contested": "contested",
    "Speculative": "speculative",
    "Project inference": "inference"
  };

  // What each label means, in the words of the home page's legend; shown when the pointer rests on a label.
  var MEANING = {
    "Established": "A textbook result or replicated finding with no serious dispute.",
    "Supported": "Good evidence or argument, with open issues that do not threaten the main point.",
    "Contested": "Credible experts disagree, or the evidence is mixed or unreplicated.",
    "Speculative": "A proposal without direct evidence.",
    "Project inference": "This project's own reasoning, not found in the literature in this form. Check it before relying on it."
  };

  function ready(run) {
    if (document.readyState !== "loading") { run(); } else { document.addEventListener("DOMContentLoaded", run); }
  }

  function make(tag, className, text) {
    var node = document.createElement(tag);
    if (className) { node.className = className; }
    if (text) { node.textContent = text; }
    return node;
  }

  function isHeading(node) {
    return !!node && /^H[1-6]$/.test(node.nodeName);
  }

  // 1. Status labels ---------------------------------------------------------------------------

  function statusLabels(main) {
    var strongs = main.querySelectorAll("strong");
    for (var i = 0; i < strongs.length; i++) {
      var strong = strongs[i];
      if (strong.children.length) { continue; }
      var text = strong.textContent.trim();
      // A label may be written with its colon or full stop inside the bold: the mark keeps the word, and the
      // punctuation stays in the sentence, after it.
      var stop = /[:.]$/.test(text) ? text.slice(-1) : "";
      var label = stop ? text.slice(0, -1) : text;
      if (!Object.prototype.hasOwnProperty.call(STATUS, label)) { continue; }
      strong.textContent = label;
      strong.classList.add("es-status", "es-status-" + STATUS[label]);
      strong.setAttribute("title", label + ": " + MEANING[label]);
      if (stop) { strong.parentNode.insertBefore(document.createTextNode(stop), strong.nextSibling); }
    }
  }

  // 2. Reading order ---------------------------------------------------------------------------
  //
  // The line reads "Previous: [..] · Next: [..]" and may end with a third part that begins "Main line"
  // and holds one link: the next stop on the main line, or where the main line resumes.

  function pager(main) {
    var paragraphs = main.querySelectorAll(":scope > p");
    var line = null;
    for (var i = paragraphs.length - 1; i >= 0 && i >= paragraphs.length - 3; i--) {
      if (/^\s*(Previous|Next|Main line)\b/.test(paragraphs[i].textContent)) { line = paragraphs[i]; break; }
    }
    if (!line) { return; }
    var cards = [];
    var kind = null;
    var label = "";
    line.childNodes.forEach(function (node) {
      if (node.nodeType === 3) {
        var text = node.textContent;
        if (/Previous:/.test(text)) { kind = "prev"; label = "Previous"; }
        if (/Next:/.test(text)) { kind = "next"; label = "Next"; }
        var mainLine = text.match(/Main line[^·]*$/);
        if (mainLine) { kind = "main"; label = mainLine[0].replace(/[:\s]+$/, ""); }
      } else if (node.nodeName === "A" && kind) {
        var card = make("a", "es-pager-" + kind);
        card.href = node.getAttribute("href");
        card.appendChild(make("span", "", label));
        card.appendChild(document.createTextNode(node.textContent));
        if (kind !== "main") { card.setAttribute("rel", kind); }
        cards.push(card);
        kind = null;
      }
    });
    if (!cards.length) { return; }
    line.textContent = "";
    cards.forEach(function (card) { line.appendChild(card); });
    line.classList.add("es-pager");
  }

  // 3. Figures ---------------------------------------------------------------------------------

  function figures(main) {
    var images = main.querySelectorAll("p > img");
    var dialog = null;
    function open(image) {
      if (!dialog) {
        dialog = make("dialog", "es-lightbox");
        var form = make("form");
        form.method = "dialog";
        form.appendChild(make("button", "", "Close"));
        dialog.appendChild(form);
        dialog.appendChild(make("img"));
        dialog.appendChild(make("p", "es-lightbox-caption"));
        dialog.addEventListener("click", function (event) { if (event.target === dialog) { dialog.close(); } });
        document.body.appendChild(dialog);
      }
      var large = dialog.querySelector("img");
      large.src = image.currentSrc || image.src;
      large.alt = image.alt;
      var caption = image.parentNode.querySelector("em");
      dialog.querySelector(".es-lightbox-caption").textContent = caption ? caption.textContent : "";
      dialog.showModal();
    }
    for (var i = 0; i < images.length; i++) {
      var image = images[i];
      if (image.getAttribute("src").indexOf("/assets/figures/") === -1) { continue; }
      var frame = image.parentNode;
      frame.classList.add("es-figure");
      // The picture that opens the home page is an emblem, and a figure with a stacked drawing for narrow
      // screens needs no scrolling: both are fitted to the column.
      if (image.classList.contains("es-hero-art") || frame.querySelector("img.es-fig-narrow")) { frame.classList.add("es-figure-fit"); }
      var canOpen = typeof HTMLDialogElement !== "undefined";
      if (canOpen) {
        image.setAttribute("tabindex", "0");
        image.setAttribute("role", "button");
        image.setAttribute("title", "Open this figure larger");
        image.addEventListener("click", function () { open(this); });
        image.addEventListener("keydown", function (event) {
          if (event.key === "Enter" || event.key === " ") { event.preventDefault(); open(this); }
        });
      }
      // A picture drawn twice has both drawings in the same frame: one line of tools serves both.
      if (!frame.querySelector(".es-figure-tools")) { tools(frame, image, canOpen ? open : null); }
    }
  }

  // The line under a figure: open it larger, or read its description (the image's text alternative) as text.
  function tools(frame, image, open) {
    var line = make("span", "es-figure-tools");
    line.appendChild(make("span", "es-figure-hint", "Scroll sideways to see all of it."));
    if (open) {
      var enlarge = make("button", "", "Enlarge");
      enlarge.type = "button";
      enlarge.addEventListener("click", function () {
        var shown = Array.prototype.filter.call(frame.querySelectorAll("img"), function (each) { return each.offsetParent !== null; });
        open(shown[0] || image);
      });
      line.appendChild(enlarge);
    }
    var description = image.getAttribute("alt");
    if (description && description.length > 80) {
      var toggle = make("button", "", "Read this figure as text");
      toggle.type = "button";
      toggle.setAttribute("aria-expanded", "false");
      var text = null;
      toggle.addEventListener("click", function () {
        if (!text) {
          text = make("span", "es-figure-text", description);
          frame.appendChild(text);
        } else {
          text.hidden = !text.hidden;
        }
        var shown = !text.hidden;
        toggle.setAttribute("aria-expanded", shown ? "true" : "false");
        toggle.textContent = shown ? "Hide the text" : "Read this figure as text";
      });
      line.appendChild(toggle);
    }
    frame.appendChild(line);
  }

  // 4. Reading depth ---------------------------------------------------------------------------
  //
  // A paragraph with class es-gist directly under a heading marks that section as technical detail and says
  // in a sentence what it shows. This adds a link past the section and tags it in the contents list. Nothing
  // is hidden: the section stays where it is, in full.

  function depth(main) {
    var gists = main.querySelectorAll("p.es-gist");
    if (!gists.length) { return; }
    var list = main.querySelector("ul#markdown-toc");
    for (var i = 0; i < gists.length; i++) {
      var gist = gists[i];
      var head = gist.previousElementSibling;
      if (!isHeading(head)) { continue; }
      var next = gist.nextElementSibling;
      while (next && !(isHeading(next) && next.nodeName <= head.nodeName)) { next = next.nextElementSibling; }
      if (next && next.id) {
        var skip = make("a", "es-skip", "Skip this section");
        skip.href = "#" + next.id;
        gist.appendChild(document.createTextNode(" "));
        gist.appendChild(skip);
      }
      if (list && head.id) {
        var link = list.querySelector('a[href="#' + head.id.replace(/["\\]/g, "\\$&") + '"]');
        if (link) { link.classList.add("es-toc-detail"); }
      }
    }
  }

  // 5. Claims at a glance ----------------------------------------------------------------------
  //
  // Counts the status labels in the page's claims table and says so on the "In brief" line, with a link to the
  // table. It is made from the table, so it cannot disagree with it.

  function claims(main) {
    var heading = main.querySelector("h2#claims-and-their-status");
    var brief = main.querySelector("h2#in-brief + ul");
    if (!heading || !brief) { return; }
    var node = heading.nextElementSibling;
    while (node && !isHeading(node) && node.nodeName !== "TABLE" && !node.querySelector("table")) {
      node = node.nextElementSibling;
    }
    if (!node || isHeading(node)) { return; }
    var counts = {};
    var total = 0;
    node.querySelectorAll("tbody tr").forEach(function (row) {
      row.querySelectorAll("td strong").forEach(function (strong) {
        var name = strong.textContent.trim().replace(/[:.]$/, "");
        if (Object.prototype.hasOwnProperty.call(STATUS, name)) { counts[name] = (counts[name] || 0) + 1; total += 1; }
      });
    });
    if (!total) { return; }
    var line = make("p", "es-claims-bar");
    line.appendChild(make("span", "es-claims-label", "Claims"));
    Object.keys(STATUS).forEach(function (name) {
      if (!counts[name]) { return; }
      var item = make("span", "es-claims-count");
      item.appendChild(document.createTextNode(counts[name] + " "));
      item.appendChild(make("strong", "", name));
      line.appendChild(item);
    });
    var link = make("a", "", "See the table");
    link.href = "#claims-and-their-status";
    line.appendChild(link);
    brief.parentNode.insertBefore(line, brief);
  }

  // 6. On this page ----------------------------------------------------------------------------

  function rail(main) {
    var list = main.querySelector("ul#markdown-toc");
    if (!list || list.querySelectorAll("a").length < 3) { return; }
    var nav = make("nav", "es-rail");
    nav.setAttribute("aria-label", "On this page");
    nav.appendChild(make("p", "es-rail-title", "On this page"));
    var copy = list.cloneNode(true);
    copy.removeAttribute("id");
    copy.querySelectorAll("[id]").forEach(function (node) { node.removeAttribute("id"); });
    nav.appendChild(copy);
    document.body.appendChild(nav);
    document.body.classList.add("es-has-rail");

    var links = Array.prototype.slice.call(nav.querySelectorAll("a"));
    var targets = links.map(function (link) {
      var id = decodeURIComponent((link.getAttribute("href") || "").replace(/^#/, ""));
      return id ? document.getElementById(id) : null;
    });
    var current = -1;
    var queued = false;
    function mark() {
      queued = false;
      var best = -1;
      for (var i = 0; i < targets.length; i++) {
        if (targets[i] && targets[i].getBoundingClientRect().top <= 140) { best = i; }
      }
      if (best === current) { return; }
      if (current >= 0) { links[current].classList.remove("es-current"); }
      if (best >= 0) {
        links[best].classList.add("es-current");
        if (links[best].scrollIntoView && nav.scrollHeight > nav.clientHeight) {
          links[best].scrollIntoView({ block: "nearest" });
        }
      }
      current = best;
    }
    window.addEventListener("scroll", function () {
      if (!queued) { queued = true; window.requestAnimationFrame(mark); }
    }, { passive: true });
    mark();
  }

  // On a narrow screen there is no rail, and the contents list would push the first section several screens
  // down: it is folded under a "Contents" line instead. Navigation only; nothing the page argues is folded.
  function foldContents(main) {
    if (!window.matchMedia || !window.matchMedia("(max-width: 49.99rem)").matches) { return; }
    var list = main.querySelector("ul#markdown-toc");
    var heading = main.querySelector("h2#contents");
    if (!list || !heading) { return; }
    var fold = make("details", "es-toc-fold");
    var summary = make("summary", "", "Contents: " + list.querySelectorAll(":scope > li").length + " sections");
    fold.appendChild(summary);
    heading.parentNode.insertBefore(fold, heading);
    fold.appendChild(list);
    heading.setAttribute("hidden", "");
  }

  // The pages use short codes for the senses of "kinetic" (K1 to K3) and of "linear" (L1 to L4) and for the six
  // requirements of the hypothesis (E1 to E6). Each code met in running text becomes a quiet link to the glossary's
  // tables of codes, and its preview gives the code's name and meaning. Decoration only: the words are unchanged.
  // Not on the glossary, which defines them, nor on the reference list, where E1 and the like are article numbers.
  var CODE_RE = /\b(K[1-3]|L[1-4]|E[1-6])\b/g;

  function codes(main) {
    var path = window.location.pathname;
    if (/\/appendix\/(glossary|references)(\.html)?$/.test(path)) { return; }
    var nav = document.querySelector('.site-nav a[href$="/appendix/glossary.html"], .site-nav a[href$="/appendix/glossary"]');
    if (!nav) { return; }
    var target = nav.getAttribute("href").replace(/#.*$/, "") + "#codes-and-conventions";
    var skip = "a, code, pre, h1, h2, h3, h4, h5, h6, blockquote.plain, p.es-gist, svg, mjx-container, script, style, #markdown-toc, .es-rail, .es-figure-text";
    var walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT, {
      acceptNode: function (node) {
        CODE_RE.lastIndex = 0;
        if (!CODE_RE.test(node.nodeValue)) { return NodeFilter.FILTER_REJECT; }
        return node.parentElement && node.parentElement.closest(skip) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT;
      }
    });
    var found = [];
    while (walker.nextNode()) { found.push(walker.currentNode); }
    found.forEach(function (node) {
      var text = node.nodeValue;
      var piece = document.createDocumentFragment();
      var last = 0;
      text.replace(CODE_RE, function (match, code, offset) {
        piece.appendChild(document.createTextNode(text.slice(last, offset)));
        var link = make("a", "es-code", code);
        link.href = target;
        piece.appendChild(link);
        last = offset + match.length;
        return match;
      });
      piece.appendChild(document.createTextNode(text.slice(last)));
      node.parentNode.replaceChild(piece, node);
    });
  }

  // 7. Progress --------------------------------------------------------------------------------

  function progress() {
    var page = document.documentElement;
    if (page.scrollHeight < 2.5 * window.innerHeight) { return; }
    var bar = make("div", "es-progress");
    bar.setAttribute("aria-hidden", "true");
    document.body.appendChild(bar);
    var queued = false;
    function draw() {
      queued = false;
      var span = page.scrollHeight - window.innerHeight;
      var done = span > 0 ? Math.min(1, Math.max(0, window.scrollY / span)) : 0;
      bar.style.transform = "scaleX(" + done.toFixed(4) + ")";
    }
    window.addEventListener("scroll", function () {
      if (!queued) { queued = true; window.requestAnimationFrame(draw); }
    }, { passive: true });
    draw();
  }

  // 8. Previews --------------------------------------------------------------------------------

  // A code (K1, L2, E3 ...) is previewed from its row in the glossary's tables of codes: name and meaning.
  var CODE_SOURCE = { kind: "Code", read: function (doc, id) {
    var rows = doc.querySelectorAll("table tr");
    for (var i = 0; i < rows.length; i++) {
      var cells = rows[i].querySelectorAll("td");
      if (cells.length >= 3 && cells[0].textContent.trim() === id) {
        var body = make("div");
        body.appendChild(make("p", "", cells[2].textContent.trim() + "."));
        var name = cells[1].textContent.trim();
        // Names are set in lower case after the code, as the pages write them ("L1, dynamically linear"), except
        // a name from a person ("K3, Hamiltonian").
        if (!/^Hamiltonian/.test(name)) { name = name.charAt(0).toLowerCase() + name.slice(1); }
        return { title: id + ", " + name, body: body };
      }
    }
    return null;
  } };

  var SOURCES = [
    { test: /\/appendix\/references\.html$/, kind: "Reference", read: readReference },
    { test: /\/appendix\/glossary\.html$/, kind: "Glossary", read: readHeading },
    { test: /\/appendix\/toy-models\.html$/, kind: "Toy model", read: readHeading }
  ];
  var pages = {};

  function load(url) {
    if (!pages[url]) {
      pages[url] = fetch(url, { credentials: "same-origin" })
        .then(function (response) { if (!response.ok) { throw new Error(response.status); } return response.text(); })
        .then(function (html) { return new DOMParser().parseFromString(html, "text/html"); });
    }
    return pages[url];
  }

  function absolutize(node, base) {
    node.querySelectorAll("a[href]").forEach(function (link) {
      try { link.href = new URL(link.getAttribute("href"), base).href; } catch (error) { /* leave it */ }
    });
    node.querySelectorAll("[id]").forEach(function (child) { child.removeAttribute("id"); });
    node.querySelectorAll(".anchor-heading").forEach(function (child) { child.remove(); });
    return node;
  }

  function readReference(doc, id, base) {
    var anchor = doc.getElementById(id);
    var item = anchor && anchor.closest("li");
    if (!item) { return null; }
    var body = make("p");
    body.innerHTML = item.innerHTML;
    return { title: "", body: absolutize(body, base) };
  }

  function readHeading(doc, id, base) {
    var node = doc.getElementById(id);
    if (!node) { return null; }
    var heading = isHeading(node) ? node : null;
    var walker = heading ? heading.nextElementSibling : node.parentNode.nextElementSibling || node.nextElementSibling;
    // An anchor placed just before a heading (the toy models) names the heading that follows it.
    while (!heading && walker) {
      if (isHeading(walker)) { heading = walker; walker = walker.nextElementSibling; break; }
      walker = walker.nextElementSibling;
    }
    if (!heading) { return null; }
    while (walker && walker.nodeName !== "P") {
      if (isHeading(walker)) { walker = null; break; }
      walker = walker.nextElementSibling;
    }
    var title = heading.cloneNode(true);
    absolutize(title, base);
    var body = make("div");
    // A glossary entry may open with a line in plain words: show it first, then the start of the entry proper.
    var room = 420;
    if (walker && walker.classList.contains("es-gloss")) {
      var plain = make("p", "es-preview-plain");
      plain.innerHTML = walker.innerHTML;
      body.appendChild(absolutize(plain, base));
      room = 260;
      walker = walker.nextElementSibling;
      while (walker && walker.nodeName !== "P") {
        if (isHeading(walker)) { walker = null; break; }
        walker = walker.nextElementSibling;
      }
    }
    if (walker) {
      var rest = make("p");
      rest.innerHTML = walker.innerHTML;
      absolutize(rest, base);
      var text = rest.textContent;
      if (text.length > room) {
        // Keep whole sentences, up to about that many characters.
        var cut = text.slice(0, room);
        var stop = Math.max(cut.lastIndexOf(". "), cut.lastIndexOf("? "));
        rest.textContent = (stop > 120 ? cut.slice(0, stop + 1) : cut.replace(/\s+\S*$/, "")) + " …";
      }
      body.appendChild(rest);
    }
    return { title: title.textContent.trim(), body: body };
  }

  function previews(main) {
    if (!window.fetch || !window.DOMParser || !window.URL) { return; }
    var touch = !!(window.matchMedia && window.matchMedia("(hover: none)").matches);

    var box = make("div", "es-preview");
    box.id = "es-preview";
    box.setAttribute("role", "tooltip");
    document.body.appendChild(box);
    var active = null;
    var showTimer = null;
    var hideTimer = null;

    function sourceFor(link) {
      var url;
      try { url = new URL(link.href); } catch (error) { return null; }
      if (url.origin !== window.location.origin || !url.hash || url.hash.length < 2) { return null; }
      if (link.classList.contains("es-code")) {
        return { source: CODE_SOURCE, page: url.origin + url.pathname, id: link.textContent.trim() };
      }
      if (url.pathname === window.location.pathname) { return null; }
      for (var i = 0; i < SOURCES.length; i++) {
        if (SOURCES[i].test.test(url.pathname)) {
          return { source: SOURCES[i], page: url.origin + url.pathname, id: decodeURIComponent(url.hash.slice(1)) };
        }
      }
      return null;
    }

    function place(link) {
      var rect = link.getClientRects()[0] || link.getBoundingClientRect();
      var width = box.offsetWidth;
      var height = box.offsetHeight;
      var left = Math.min(Math.max(8, rect.left), window.innerWidth - width - 8);
      var below = rect.bottom + 8;
      var top = below + height > window.innerHeight - 8 && rect.top - height - 8 > 8 ? rect.top - height - 8 : below;
      box.style.left = (left + window.scrollX) + "px";
      box.style.top = (top + window.scrollY) + "px";
    }

    function hide() {
      window.clearTimeout(showTimer);
      box.classList.remove("es-open");
      if (active) { active.removeAttribute("aria-describedby"); }
      active = null;
    }

    function show(link, found, tapped) {
      load(found.page).then(function (doc) {
        if (active !== link) { return; }
        var entry = found.source.read(doc, found.id, found.page);
        if (!entry) {
          // Nothing to preview: on a touch screen the tap was held back, so follow the link now.
          if (tapped) { window.location.href = link.href; }
          return;
        }
        box.textContent = "";
        box.appendChild(make("p", "es-preview-kind", found.source.kind));
        if (entry.title) { box.appendChild(make("p", "es-preview-title", entry.title)); }
        box.appendChild(entry.body);
        if (tapped) {
          var go = make("a", "es-preview-go", found.source === CODE_SOURCE ? "See all the codes" : "Open the entry");
          go.href = link.href;
          box.appendChild(go);
        }
        place(link);
        link.setAttribute("aria-describedby", "es-preview");
        box.classList.add("es-open");
      }).catch(function () {
        if (tapped) { window.location.href = link.href; }
      });
    }

    function linkOf(event) {
      var link = event.target.closest && event.target.closest("a[href]");
      return link && main.contains(link) ? link : null;
    }

    if (touch) {
      // First tap: the preview, with a link on to the entry. A second tap on the same link follows it.
      main.addEventListener("click", function (event) {
        var link = linkOf(event);
        if (!link || event.metaKey || event.ctrlKey || event.shiftKey) { return; }
        var found = sourceFor(link);
        if (!found || active === link) { return; }
        event.preventDefault();
        hide();
        active = link;
        show(link, found, true);
      });
      document.addEventListener("click", function (event) {
        if (!active || box.contains(event.target) || (event.target.closest && event.target.closest("a[href]") === active)) { return; }
        hide();
      });
      return;
    }

    function enter(event) {
      var link = linkOf(event);
      if (!link) { return; }
      var found = sourceFor(link);
      if (!found) { return; }
      window.clearTimeout(hideTimer);
      if (active === link) { return; }
      hide();
      active = link;
      showTimer = window.setTimeout(function () { show(link, found, false); }, event.type === "focusin" ? 0 : 220);
    }

    function leave(event) {
      var link = linkOf(event);
      if (!link || link !== active) { return; }
      window.clearTimeout(hideTimer);
      hideTimer = window.setTimeout(hide, 180);
    }

    main.addEventListener("mouseover", enter);
    main.addEventListener("mouseout", leave);
    main.addEventListener("focusin", enter);
    main.addEventListener("focusout", leave);
    box.addEventListener("mouseenter", function () { window.clearTimeout(hideTimer); });
    box.addEventListener("mouseleave", function () { hideTimer = window.setTimeout(hide, 180); });
    document.addEventListener("keydown", function (event) { if (event.key === "Escape") { hide(); } });
    window.addEventListener("scroll", function () { if (active) { hide(); } }, { passive: true });
  }

  // 9. Color scheme ----------------------------------------------------------------------------
  //
  // The page head links the light stylesheet for readers whose device asks for light (and for print), and
  // applies a remembered choice before the page is drawn. This adds the switch. A forced choice is carried to
  // the figures, each of which holds both sets of colors, by a fragment on its address.

  function scheme() {
    var root = document.documentElement;
    var sheet = document.getElementById("es-light-sheet");
    var header = document.getElementById("main-header");
    if (!sheet || !header) { return; }
    var fallback = sheet.getAttribute("data-default-media") || "(prefers-color-scheme: light), print";
    var declared = root.getAttribute("data-es-default") || "dark light";

    function remembered() {
      try {
        var value = window.localStorage.getItem("es-scheme");
        return value === "light" || value === "dark" ? value : "auto";
      } catch (error) { return "auto"; }
    }

    function paint(images, forced) {
      for (var i = 0; i < images.length; i++) {
        var src = images[i].getAttribute("src").replace(/#es-(light|dark)$/, "");
        var next = forced ? src + "#es-" + forced : src;
        if (next !== images[i].getAttribute("src")) { images[i].setAttribute("src", next); }
      }
    }

    function apply(choice) {
      var forced = choice === "auto" ? root.getAttribute("data-es-forced-default") : choice;
      sheet.media = forced === "light" ? "all" : forced === "dark" ? "print" : fallback;
      if (forced) { root.setAttribute("data-es-scheme", forced); } else { root.removeAttribute("data-es-scheme"); }
      var meta = document.getElementById("es-color-scheme");
      if (meta) { meta.setAttribute("content", forced || declared); }
      paint(document.querySelectorAll('img[src*="/assets/figures/"]'), forced);
    }

    var group = make("div", "es-scheme");
    group.setAttribute("role", "group");
    group.setAttribute("aria-label", "Color scheme");
    var buttons = {};
    [["auto", "Auto", "Follow this device's light or dark setting"], ["light", "Light", "Light color scheme"],
      ["dark", "Dark", "Dark color scheme"]].forEach(function (option) {
      var button = make("button", "", option[1]);
      button.type = "button";
      button.setAttribute("title", option[2]);
      button.addEventListener("click", function () {
        try {
          if (option[0] === "auto") { window.localStorage.removeItem("es-scheme"); } else { window.localStorage.setItem("es-scheme", option[0]); }
        } catch (error) { /* not remembered; still applied for this page */ }
        apply(option[0]);
        draw(option[0]);
      });
      buttons[option[0]] = button;
      group.appendChild(button);
    });

    function draw(choice) {
      Object.keys(buttons).forEach(function (name) {
        buttons[name].setAttribute("aria-pressed", name === choice ? "true" : "false");
      });
    }

    var choice = remembered();
    apply(choice);
    draw(choice);
    header.appendChild(group);

    // Paper is light whatever the screen shows: the figures follow for the length of the print. And a fold
    // that holds argument (the home page's seven findings) is opened for the print, then closed again.
    var opened = [];
    window.addEventListener("beforeprint", function () {
      paint(document.querySelectorAll('img[src*="/assets/figures/"]'), "light");
      opened = Array.prototype.filter.call(document.querySelectorAll("details.es-findings-fold:not([open])"), function (fold) {
        fold.open = true;
        return true;
      });
    });
    window.addEventListener("afterprint", function () {
      apply(remembered());
      opened.forEach(function (fold) { fold.open = false; });
      opened = [];
    });
  }

  ready(function () {
    try { scheme(); } catch (error) { if (window.console) { console.warn("ephemeral.js:", error); } }
    var main = document.querySelector(".main-content main");
    if (!main) { return; }
    var steps = [depth, claims, statusLabels, codes, pager, figures, rail, foldContents, previews];
    steps.forEach(function (step) {
      try { step(main); } catch (error) { if (window.console) { console.warn("ephemeral.js:", error); } }
    });
    try { progress(); } catch (error) { /* decorative */ }
  });
})();
