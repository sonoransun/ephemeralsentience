/* EphemeralSentience: small reading aids, all optional.
 *
 * Every page reads correctly without this script; it only decorates what the Markdown already says.
 *   1. Status labels   bold "Established", "Supported", "Contested", "Speculative" and
 *                      "Project inference" become colored labels (the word stays).
 *   2. Reading order   the closing "Previous: ... · Next: ..." line becomes two cards.
 *   3. Figures         a figure opens large when clicked or activated from the keyboard.
 *   4. On this page    on wide screens the page's contents list moves to a rail that follows the reader.
 *   5. Progress        a thin line shows how far down a long page the reader is.
 *   6. Previews        hovering or focusing a citation, a glossary term or a toy-model link shows the
 *                      entry it points to, fetched once from the reference list, glossary or models page.
 * No dependencies, no tracking, nothing stored.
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

  function ready(run) {
    if (document.readyState !== "loading") { run(); } else { document.addEventListener("DOMContentLoaded", run); }
  }

  function make(tag, className, text) {
    var node = document.createElement(tag);
    if (className) { node.className = className; }
    if (text) { node.textContent = text; }
    return node;
  }

  // 1. Status labels ---------------------------------------------------------------------------

  function statusLabels(main) {
    var strongs = main.querySelectorAll("strong");
    for (var i = 0; i < strongs.length; i++) {
      var strong = strongs[i];
      if (strong.children.length) { continue; }
      var text = strong.textContent.trim();
      var colon = text.slice(-1) === ":";
      var label = colon ? text.slice(0, -1) : text;
      if (!Object.prototype.hasOwnProperty.call(STATUS, label)) { continue; }
      strong.textContent = label;
      strong.classList.add("es-status", "es-status-" + STATUS[label]);
    }
  }

  // 2. Reading order ---------------------------------------------------------------------------

  function pager(main) {
    var paragraphs = main.querySelectorAll(":scope > p");
    var line = null;
    for (var i = paragraphs.length - 1; i >= 0 && i >= paragraphs.length - 3; i--) {
      if (/^\s*(Previous|Next):/.test(paragraphs[i].textContent)) { line = paragraphs[i]; break; }
    }
    if (!line) { return; }
    var cards = [];
    var kind = null;
    line.childNodes.forEach(function (node) {
      if (node.nodeType === 3) {
        if (/Previous:/.test(node.textContent)) { kind = "prev"; }
        if (/Next:/.test(node.textContent)) { kind = "next"; }
      } else if (node.nodeName === "A" && kind) {
        var card = make("a", "es-pager-" + kind);
        card.href = node.getAttribute("href");
        card.appendChild(make("span", "", kind === "prev" ? "Previous" : "Next"));
        card.appendChild(document.createTextNode(node.textContent));
        card.setAttribute("rel", kind);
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
        dialog.addEventListener("click", function (event) { if (event.target === dialog) { dialog.close(); } });
        document.body.appendChild(dialog);
      }
      var large = dialog.querySelector("img");
      large.src = image.currentSrc || image.src;
      large.alt = image.alt;
      dialog.showModal();
    }
    for (var i = 0; i < images.length; i++) {
      var image = images[i];
      if (image.getAttribute("src").indexOf("/assets/figures/") === -1) { continue; }
      image.parentNode.classList.add("es-figure");
      if (typeof HTMLDialogElement === "undefined") { continue; }
      image.setAttribute("tabindex", "0");
      image.setAttribute("role", "button");
      image.setAttribute("title", "Open this figure larger");
      image.addEventListener("click", function () { open(this); });
      image.addEventListener("keydown", function (event) {
        if (event.key === "Enter" || event.key === " ") { event.preventDefault(); open(this); }
      });
    }
  }

  // 4. On this page ----------------------------------------------------------------------------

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

  // 5. Progress --------------------------------------------------------------------------------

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

  // 6. Previews --------------------------------------------------------------------------------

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
    var heading = /^H[1-6]$/.test(node.nodeName) ? node : null;
    var walker = heading ? heading.nextElementSibling : node.parentNode.nextElementSibling || node.nextElementSibling;
    // An anchor placed just before a heading (the toy models) names the heading that follows it.
    while (!heading && walker) {
      if (/^H[1-6]$/.test(walker.nodeName)) { heading = walker; walker = walker.nextElementSibling; break; }
      walker = walker.nextElementSibling;
    }
    if (!heading) { return null; }
    while (walker && walker.nodeName !== "P") {
      if (/^H[1-6]$/.test(walker.nodeName)) { walker = null; break; }
      walker = walker.nextElementSibling;
    }
    var title = heading.cloneNode(true);
    absolutize(title, base);
    var body = make("p");
    if (walker) {
      body.innerHTML = walker.innerHTML;
      absolutize(body, base);
      var text = body.textContent;
      if (text.length > 420) {
        // Keep whole sentences, up to about 420 characters.
        var cut = text.slice(0, 420);
        var stop = Math.max(cut.lastIndexOf(". "), cut.lastIndexOf("? "));
        body.textContent = (stop > 150 ? cut.slice(0, stop + 1) : cut.replace(/\s+\S*$/, "")) + " …";
      }
    }
    return { title: title.textContent.trim(), body: body };
  }

  function previews(main) {
    if (!window.fetch || !window.DOMParser || !window.URL) { return; }
    if (window.matchMedia && window.matchMedia("(hover: none)").matches) { return; }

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

    function show(link, found) {
      load(found.page).then(function (doc) {
        if (active !== link) { return; }
        var entry = found.source.read(doc, found.id, found.page);
        if (!entry) { return; }
        box.textContent = "";
        box.appendChild(make("p", "es-preview-kind", found.source.kind));
        if (entry.title) { box.appendChild(make("p", "es-preview-title", entry.title)); }
        box.appendChild(entry.body);
        place(link);
        link.setAttribute("aria-describedby", "es-preview");
        box.classList.add("es-open");
      }).catch(function () { /* no preview; the link still works */ });
    }

    function enter(event) {
      var link = event.target.closest && event.target.closest("a[href]");
      if (!link || !main.contains(link)) { return; }
      var found = sourceFor(link);
      if (!found) { return; }
      window.clearTimeout(hideTimer);
      if (active === link) { return; }
      hide();
      active = link;
      showTimer = window.setTimeout(function () { show(link, found); }, event.type === "focusin" ? 0 : 220);
    }

    function leave(event) {
      var link = event.target.closest && event.target.closest("a[href]");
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

  ready(function () {
    var main = document.querySelector(".main-content main");
    if (!main) { return; }
    var steps = [statusLabels, pager, figures, rail, previews];
    steps.forEach(function (step) {
      try { step(main); } catch (error) { if (window.console) { console.warn("ephemeral.js:", error); } }
    });
    try { progress(); } catch (error) { /* decorative */ }
  });
})();
