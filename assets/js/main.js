/* Tube Karaoke — shared script for every page (language, nav, animations). */
(function () {
  "use strict";

  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var root = document.documentElement;

  /* ---------- Language (vi / en) ---------- */
  var I18N = window.TK_I18N || {};
  // The HTML is written in Vietnamese: keep it as the "vi" dictionary.
  if (!I18N.vi) {
    I18N.vi = {};
    document.querySelectorAll("[data-i18n]").forEach(function (el) { I18N.vi[el.getAttribute("data-i18n")] = el.innerHTML; });
    if (I18N.en) I18N.vi["meta.title"] = document.title;
  }
  function store(key, value) {
    try {
      if (value === undefined) return localStorage.getItem(key);
      localStorage.setItem(key, value);
    } catch (e) { return null; }
  }
  function initialLang() {
    var q = new URLSearchParams(location.search).get("lang");
    if (q === "vi" || q === "en") return q;
    var saved = store("tk-lang");
    if (saved === "vi" || saved === "en") return saved;
    return (navigator.language || "vi").toLowerCase().indexOf("vi") === 0 ? "vi" : "en";
  }
  function applyLang(lang) {
    root.lang = lang;
    var dict = I18N[lang];
    if (dict) {
      document.querySelectorAll("[data-i18n]").forEach(function (el) {
        var v = dict[el.getAttribute("data-i18n")];
        if (v != null) el.innerHTML = v;
      });
      if (dict["meta.title"]) document.title = dict["meta.title"];
    }
    document.querySelectorAll("[data-title-" + lang + "]").forEach(function (el) {
      document.title = el.getAttribute("data-title-" + lang);
    });
    document.querySelectorAll(".lang-btn").forEach(function (b) { b.textContent = lang === "vi" ? "EN" : "VI"; });
    store("tk-lang", lang);
  }
  applyLang(initialLang());
  document.querySelectorAll(".lang-btn").forEach(function (b) {
    b.addEventListener("click", function () { applyLang(root.lang === "vi" ? "en" : "vi"); });
  });

  /* ---------- Nav + scroll progress ---------- */
  var nav = document.querySelector(".nav");
  var bar = document.querySelector(".progress");
  var heroBg = document.querySelector(".hero .hero-bg");
  function onScroll() {
    var y = window.scrollY;
    if (nav) nav.classList.toggle("scrolled", y > 20);
    if (bar) {
      var h = document.documentElement.scrollHeight - innerHeight;
      bar.style.transform = "scaleX(" + (h > 0 ? y / h : 0) + ")";
    }
    if (heroBg && !reduced && y < innerHeight) heroBg.style.translate = "0 " + y * 0.3 + "px";
  }
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  var menuBtn = document.querySelector(".menu-btn");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open);
    });
    nav.querySelectorAll(".nav-links a").forEach(function (a) {
      a.addEventListener("click", function () { nav.classList.remove("open"); menuBtn.setAttribute("aria-expanded", "false"); });
    });
  }

  /* ---------- Reveal on scroll ---------- */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduced) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.15, rootMargin: "0px 0px -40px 0px" });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }

  /* ---------- Generated decorations ---------- */
  function rand(a, b) { return a + Math.random() * (b - a); }

  document.querySelectorAll(".bokeh").forEach(function (box) {
    var n = innerWidth < 700 ? 10 : 18;
    for (var i = 0; i < n; i++) {
      var s = rand(14, 70);
      var el = document.createElement("i");
      el.style.cssText = "width:" + s + "px;height:" + s + "px;left:" + rand(0, 100) + "%;top:" + rand(20, 100) +
        "%;animation-duration:" + rand(7, 15) + "s;animation-delay:" + rand(-15, 0) + "s";
      box.appendChild(el);
    }
  });

  document.querySelectorAll(".notes").forEach(function (box) {
    var glyphs = ["♪", "♫", "♩", "♬"];
    for (var i = 0; i < 8; i++) {
      var el = document.createElement("span");
      el.textContent = glyphs[i % glyphs.length];
      el.style.left = rand(15, 80) + "%";
      el.style.top = rand(40, 75) + "%";
      el.style.fontSize = rand(18, 34) + "px";
      el.style.setProperty("--dx", rand(-80, 80) + "px");
      el.style.setProperty("--rot", rand(-40, 40) + "deg");
      el.style.animationDelay = (i * 0.65) + "s";
      el.style.animationDuration = rand(4, 6) + "s";
      box.appendChild(el);
    }
  });

  document.querySelectorAll(".eq, .mini-eq").forEach(function (box) {
    var n = +box.getAttribute("data-bars") || 5;
    for (var i = 0; i < n; i++) {
      var el = document.createElement("i");
      el.style.animationDuration = rand(0.35, 0.9) + "s";
      el.style.animationDelay = rand(-1, 0) + "s";
      box.appendChild(el);
    }
  });

  /* ---------- Feature cards: spotlight + tilt ---------- */
  if (!reduced && matchMedia("(hover: hover)").matches) {
    document.querySelectorAll(".feature").forEach(function (card) {
      card.addEventListener("mousemove", function (e) {
        var r = card.getBoundingClientRect();
        var x = e.clientX - r.left, y = e.clientY - r.top;
        card.style.setProperty("--mx", x + "px");
        card.style.setProperty("--my", y + "px");
        var rx = ((y / r.height) - 0.5) * -8, ry = ((x / r.width) - 0.5) * 8;
        card.style.transform = "perspective(800px) rotateX(" + rx + "deg) rotateY(" + ry + "deg) translateY(-4px)";
      });
      card.addEventListener("mouseleave", function () { card.style.transform = ""; });
    });

    var visual = document.querySelector(".hero-visual");
    if (visual) {
      addEventListener("mousemove", function (e) {
        var dx = (e.clientX / innerWidth - 0.5) * 24, dy = (e.clientY / innerHeight - 0.5) * 24;
        visual.style.transform = "translate(" + dx + "px," + dy + "px)";
      });
    }
  }

  /* ---------- Counters ---------- */
  var counters = document.querySelectorAll("[data-count]");
  function runCounter(el) {
    var target = +el.getAttribute("data-count"), suffix = el.getAttribute("data-suffix") || "";
    if (reduced) { el.textContent = target + suffix; return; }
    var t0 = performance.now(), dur = 1600;
    (function tick(t) {
      var p = Math.min(1, (t - t0) / dur), eased = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(target * eased) + suffix;
      if (p < 1) requestAnimationFrame(tick);
    })(t0);
  }
  if ("IntersectionObserver" in window) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { runCounter(e.target); co.unobserve(e.target); } });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { co.observe(el); });
  } else counters.forEach(runCounter);

  /* ---------- How-it-works steps cycle ---------- */
  var steps = document.querySelectorAll(".steps li");
  if (steps.length && !reduced) {
    var idx = 0, paused = false;
    steps.forEach(function (li, i) {
      li.addEventListener("mouseenter", function () { paused = true; setActive(i); });
      li.addEventListener("mouseleave", function () { paused = false; });
    });
    function setActive(i) { steps.forEach(function (li, j) { li.classList.toggle("active", i === j); }); idx = i; }
    setActive(0);
    setInterval(function () { if (!paused) setActive((idx + 1) % steps.length); }, 2600);
  }

  /* ---------- Footer year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
