// Scroll-reveal sobre, respecte prefers-reduced-motion. Aucune lib.
(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var els = document.querySelectorAll(".reveal:not(.reveal-in)");

  function show(el) {
    el.classList.add("in");
  }

  function revealInView() {
    els.forEach(function (e) {
      if (e.classList.contains("in")) return;
      var r = e.getBoundingClientRect();
      if (r.top < window.innerHeight * 0.92 && r.bottom > 0) {
        show(e);
      }
    });
  }

  if (reduce || !("IntersectionObserver" in window)) {
    els.forEach(show);
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          show(en.target);
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0.08, rootMargin: "0px 0px -4% 0px" });
    els.forEach(function (e) { io.observe(e); });
    revealInView();
    window.addEventListener("load", revealInView);
    window.addEventListener("resize", revealInView);
  }

  var drawer = document.querySelector("header .nav");
  var burger = document.querySelector("header .bar > .nav-toggle");
  var mqMobile = window.matchMedia("(max-width: 1079px)");
  function syncDrawer() {
    var open = document.body.classList.contains("nav-open");
    var isMobile = mqMobile.matches;
    // inert/aria-hidden UNIQUEMENT quand le tiroir mobile est fermé.
    // Sur desktop la nav doit toujours rester cliquable (sinon toute la navbar est morte).
    var hide = isMobile && !open;
    if (drawer) {
      drawer.setAttribute("aria-hidden", hide ? "true" : "false");
      if ("inert" in drawer) drawer.inert = hide;
    }
    if (burger) burger.setAttribute("aria-expanded", open ? "true" : "false");
    // Verrou de scroll robuste (iOS compris) quand le tiroir mobile est ouvert.
    if (open && isMobile) {
      if (!document.body.hasAttribute("data-scroll-lock")) {
        var sy = window.scrollY || window.pageYOffset || 0;
        document.body.setAttribute("data-scroll-lock", String(sy));
        document.body.style.position = "fixed";
        document.body.style.top = -sy + "px";
        document.body.style.left = "0";
        document.body.style.right = "0";
        document.body.style.width = "100%";
      }
    } else if (document.body.hasAttribute("data-scroll-lock")) {
      var y = parseInt(document.body.getAttribute("data-scroll-lock") || "0", 10);
      document.body.removeAttribute("data-scroll-lock");
      document.body.style.position = "";
      document.body.style.top = "";
      document.body.style.left = "";
      document.body.style.right = "";
      document.body.style.width = "";
      window.scrollTo({ top: y, left: 0, behavior: "instant" });
    }
  }
  syncDrawer();
  new MutationObserver(syncDrawer).observe(document.body, {
    attributes: true,
    attributeFilter: ["class"],
  });
  // Repasser en desktop doit réactiver la nav (retirer inert) et lever un éventuel verrou.
  if (mqMobile.addEventListener) mqMobile.addEventListener("change", syncDrawer);
  else if (mqMobile.addListener) mqMobile.addListener(syncDrawer);

  document.querySelectorAll(".nav a").forEach(function (a) {
    a.addEventListener("click", function () {
      document.body.classList.remove("nav-open");
    });
  });

  document.querySelectorAll(".nav-dd").forEach(function (dd) {
    var btn = dd.querySelector(".nav-dd__btn");
    if (!btn) return;
    btn.addEventListener("click", function (ev) {
      if (window.matchMedia("(max-width: 1079px)").matches) return;
      ev.preventDefault();
      var open = !dd.classList.contains("is-open");
      document.querySelectorAll(".nav-dd.is-open").forEach(function (other) {
        other.classList.remove("is-open");
        var b = other.querySelector(".nav-dd__btn");
        if (b) b.setAttribute("aria-expanded", "false");
      });
      dd.classList.toggle("is-open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });
  document.addEventListener("click", function (ev) {
    document.querySelectorAll(".nav-dd.is-open").forEach(function (dd) {
      if (!dd.contains(ev.target)) {
        dd.classList.remove("is-open");
        var b = dd.querySelector(".nav-dd__btn");
        if (b) b.setAttribute("aria-expanded", "false");
      }
    });
  });
  document.addEventListener("keydown", function (ev) {
    if (ev.key !== "Escape") return;
    if (document.body.classList.contains("nav-open")) {
      document.body.classList.remove("nav-open");
      var tg = document.querySelector(".bar > .nav-toggle");
      if (tg) tg.focus();
    }
    document.querySelectorAll(".nav-dd.is-open").forEach(function (dd) {
      dd.classList.remove("is-open");
      var b = dd.querySelector(".nav-dd__btn");
      if (b) b.setAttribute("aria-expanded", "false");
    });
  });

  document.querySelectorAll("img").forEach(function (img) {
    img.setAttribute("draggable", "false");
    img.addEventListener("dragstart", function (ev) { ev.preventDefault(); });
  });

  var stack = document.querySelector(".polaroids");
  if (stack && stack.children.length > 1) {
    var EASE = "cubic-bezier(0.65, 0, 0.35, 1)";
    var DUR = 1150;
    // Slots de devant -> fond : recul progressif (bas-droite), plus petit, légère rotation.
    var POSES = [
      { x: 0.02, y: 0.00, r: -5, s: 1.00 },
      { x: 0.09, y: 0.06, r: 4, s: 0.925 },
      { x: 0.16, y: 0.12, r: -2, s: 0.85 },
      { x: 0.235, y: 0.185, r: 3, s: 0.775 },
      { x: 0.31, y: 0.25, r: 2, s: 0.70 }
    ];
    function tf(x, y, r, s) {
      return "translate3d(" + x + "px," + y + "px,0) rotate(" + r + "deg) scale(" + s + ")";
    }
    function fanShift() {
      if (!window.matchMedia("(max-width: 959px)").matches) return 0;
      var n = stack.children.length;
      var front = stack.children[0];
      if (!n || !front) return 0;
      var last = POSES[Math.min(n - 1, POSES.length - 1)];
      var W = stack.clientWidth;
      var cardW = front.offsetWidth;
      var left = POSES[0].x * W;
      var right = last.x * W + cardW * last.s + cardW * 0.08;
      return (W - (right - left)) / 2 - left;
    }
    function poseAt(i) {
      var p = POSES[Math.min(i, POSES.length - 1)];
      return tf(p.x * stack.clientWidth + fanShift(), p.y * stack.clientHeight, p.r, p.s);
    }
    function layout() {
      [].forEach.call(stack.children, function (card, i) {
        card.setAttribute("data-slot", String(i));
        card.style.transform = poseAt(i);
        card.style.zIndex = String(10 - i);
        card.style.opacity = "1";
        card.style.willChange = "transform";
      });
    }
    layout();
    var busy = false;
    window.addEventListener("resize", function () { if (!busy) layout(); });
    if (!reduce && stack.animate) {
      function cycle() {
        if (busy || document.hidden) return;
        var cards = [].slice.call(stack.children);
        var n = cards.length;
        if (n < 2) return;
        busy = true;
        var front = cards[0];
        var W = stack.clientWidth, H = stack.clientHeight;
        var p0 = POSES[0];
        // Fondu enchaîné : la carte de devant se dissout SUR PLACE (léger lift, aucun déplacement
        // latéral), puis réapparaît tout au fond en fondu. Aucune carte ne traverse le dessus d'une autre.
        // Mobile : la carte sort sur le côté (jamais vers le haut, où se trouve le texte).
        var isMobile = window.matchMedia("(max-width: 959px)").matches;
        var liftT = isMobile
          ? tf(p0.x * W + fanShift() - 0.22 * W, p0.y * H, p0.r - 8, 1.0)
          : tf(p0.x * W + fanShift(), (p0.y - 0.05) * H, p0.r - 3, 1.03);
        front.style.zIndex = "20";
        var fAnim = front.animate([
          { transform: poseAt(0), opacity: 1, offset: 0 },
          { transform: liftT, opacity: 0, offset: 0.42 },
          { transform: poseAt(n - 1), opacity: 0, offset: 0.5 },
          { transform: poseAt(n - 1), opacity: 1, offset: 1 }
        ], { duration: DUR, easing: "cubic-bezier(0.5, 0, 0.2, 1)", fill: "forwards" });
        // Dès qu'elle est invisible (fondue), on la place au fond (derrière) : le changement de plan ne se voit pas.
        window.setTimeout(function () { front.style.zIndex = "1"; }, Math.round(DUR * 0.42));
        // Toutes les autres avancent d'un cran, en même temps (c'est ce qui rend le mouvement fluide).
        for (var i = 1; i < n; i++) {
          cards[i].style.zIndex = String(10 - (i - 1));
          cards[i].animate([
            { transform: poseAt(i) },
            { transform: poseAt(i - 1) }
          ], { duration: DUR, easing: EASE, fill: "forwards" });
        }
        var done = false;
        function finish() {
          if (done) return;
          done = true;
          try {
            [].forEach.call(stack.children, function (c) {
              c.getAnimations().forEach(function (a) { a.cancel(); });
            });
          } catch (e) {}
          stack.appendChild(front);
          layout();
          busy = false;
        }
        if (fAnim.finished) fAnim.finished.then(finish, finish);
        else fAnim.onfinish = finish;
        window.setTimeout(finish, DUR + 140);
      }
      window.setInterval(cycle, 4200);
    }
  }

  var faqItems = document.querySelectorAll(".faq-item");
  if (faqItems.length && !reduce) {
    faqItems.forEach(function (item) {
      var body = item.querySelector(".faq-a");
      var sum = item.querySelector("summary");
      if (!body || !sum) return;
      function closeItem(el) {
        var b = el.querySelector(".faq-a");
        el.classList.remove("is-open");
        if (b) b.style.gridTemplateRows = "0fr";
        window.clearTimeout(el._faqT);
        el._faqT = window.setTimeout(function () {
          el.removeAttribute("open");
        }, 460);
      }
      function openItem(el) {
        window.clearTimeout(el._faqT);
        el.setAttribute("open", "");
        el.classList.add("is-open");
        var b = el.querySelector(".faq-a");
        if (!b) return;
        b.style.gridTemplateRows = "0fr";
        window.requestAnimationFrame(function () {
          window.requestAnimationFrame(function () {
            b.style.gridTemplateRows = "1fr";
          });
        });
      }
      sum.addEventListener("click", function (ev) {
        ev.preventDefault();
        var willOpen = !item.classList.contains("is-open");
        faqItems.forEach(function (other) {
          if (other !== item && other.classList.contains("is-open")) closeItem(other);
        });
        if (willOpen) openItem(item);
        else closeItem(item);
      });
    });
  }
})();

/* Avis : aperçu court, puis révélation des extraits supplémentaires */
(function () {
  var list = document.getElementById("avis-list");
  var button = document.querySelector("[data-avis-toggle]");
  if (!list || !button) return;
  button.addEventListener("click", function () {
    var expanded = list.classList.toggle("is-expanded");
    list.classList.toggle("is-collapsed", !expanded);
    button.setAttribute("aria-expanded", expanded ? "true" : "false");
    button.textContent = expanded ? "Réduire les avis" : "Voir plus d'avis";
  });
})();

/* Lightbox : cliquer une image de contenu pour l'agrandir (mobile-first) */
(function () {
  var SEL = ".p-frame img, .g-frame img, .ref-showcase__frame img, .tech-card__img img, .inst-card__img img, .rest-ba img, .rest-steps img";
  var imgs = [].slice.call(document.querySelectorAll(SEL)).filter(function (im) { return !im.closest("a"); });
  if (!imgs.length) return;
  var box, boxImg, sY = 0;
  function build() {
    box = document.createElement("div");
    box.className = "lbox";
    box.innerHTML = '<button type="button" class="lbox__close" aria-label="Fermer">×</button><img class="lbox__img" alt="">';
    document.body.appendChild(box);
    boxImg = box.querySelector(".lbox__img");
    box.addEventListener("click", function (e) {
      if (e.target === box || e.target.classList.contains("lbox__close")) close();
    });
  }
  function open(src, alt) {
    if (!box) build();
    boxImg.setAttribute("src", src);
    boxImg.setAttribute("alt", alt || "");
    sY = window.scrollY || 0;
    document.body.style.top = -sY + "px";
    document.body.classList.add("lbox-open");
    box.classList.add("is-open");
  }
  function close() {
    if (!box) return;
    box.classList.remove("is-open");
    document.body.classList.remove("lbox-open");
    document.body.style.top = "";
    window.scrollTo({ top: sY, left: 0, behavior: "instant" });
  }
  imgs.forEach(function (im) {
    im.classList.add("zoomable");
    im.addEventListener("click", function () { open(im.currentSrc || im.src, im.alt); });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && box && box.classList.contains("is-open")) close();
  });
})();

/* Consentement cookies (remplace Axeptio de l'ancien site) : carte, calendrier et GA4 seulement après « Accepter » */
(function () {
  var KEY = "ac-consent";
  var box = document.querySelector(".ck");
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function loadEmbeds() {
    document.querySelectorAll("iframe[data-consent-src]").forEach(function (f) {
      f.src = f.getAttribute("data-consent-src"); f.removeAttribute("data-consent-src");
      var g = f.parentNode.querySelector(".c-map__gate"); if (g) g.remove();
    });
    if (window.acLoadCal && !window.__calLoaded) { window.__calLoaded = true; window.acLoadCal(); }
    document.querySelectorAll(".c-map__gate").forEach(function (g) { g.remove(); });
  }
  function loadGA() {
    var id = box && box.getAttribute("data-ga");
    if (!id || window.__gaLoaded) return; window.__gaLoaded = true;
    var sc = document.createElement("script"); sc.async = true;
    sc.src = "https://www.googletagmanager.com/gtag/js?id=" + id; document.head.appendChild(sc);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date()); window.gtag("config", id, { anonymize_ip: true });
  }
  function decide(v) { set(v); if (box) box.hidden = true; if (v === "yes") { loadEmbeds(); loadGA(); } }
  document.querySelectorAll("[data-consent-accept]").forEach(function (b) { b.addEventListener("click", function () { decide("yes"); }); });
  document.querySelectorAll("[data-consent-refuse]").forEach(function (b) { b.addEventListener("click", function () { decide("no"); }); });
  /* Bouton d'une seule intégration (carte ou calendrier) : charge cet élément, sans accepter Google Analytics */
  document.querySelectorAll("[data-consent-one]").forEach(function (b) {
    b.addEventListener("click", function () {
      var wrap = b.closest(".c-map, .rdv-embed"); if (!wrap) return;
      var f = wrap.querySelector("iframe[data-consent-src]");
      if (f) { f.src = f.getAttribute("data-consent-src"); f.removeAttribute("data-consent-src"); }
      if (wrap.classList.contains("rdv-embed") && window.acLoadCal && !window.__calLoaded) { window.__calLoaded = true; window.acLoadCal(); }
      var g = wrap.querySelector(".c-map__gate"); if (g) g.remove();
    });
  });
  /* « Gérer les cookies » : rouvre la bannière */
  document.querySelectorAll("[data-consent-reset]").forEach(function (b) {
    b.addEventListener("click", function () { try { localStorage.removeItem(KEY); } catch (e) {} if (box) { box.hidden = false; var y = box.querySelector("[data-consent-accept]"); if (y) y.focus(); } });
  });
  var v = get();
  if (v === "yes") { loadEmbeds(); loadGA(); }
  else if (!v && box) box.hidden = false;
})();

/* Ancres internes : charge d'abord les images au-dessus de la cible (lazy) puis défile, pour arriver au bon endroit */
(function () {
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href^="#"]');
    if (!a) return;
    var id = a.getAttribute("href").slice(1); if (!id) return;
    var t = document.getElementById(id); if (!t) return;
    ev.preventDefault();
    var imgs = [].slice.call(document.querySelectorAll("img")).filter(function (i) {
      return i.compareDocumentPosition(t) & Node.DOCUMENT_POSITION_FOLLOWING && !i.complete;
    });
    imgs.forEach(function (i) { i.loading = "eager"; });
    var wait = imgs.map(function (i) { return new Promise(function (r) { i.addEventListener("load", r, { once: true }); i.addEventListener("error", r, { once: true }); }); });
    Promise.race([Promise.all(wait), new Promise(function (r) { setTimeout(r, 1500); })]).then(function () {
      t.scrollIntoView({ behavior: "smooth", block: "start" });
      history.replaceState(null, "", "#" + id);
    });
  });
})();

/* Téléphone / e-mail : sur ordinateur, tel: ne fait rien et mailto: dépend d'une messagerie installée.
   On copie donc toujours le numéro ou l'adresse et on l'affiche dans un message de confirmation. */
(function () {
  var touch = window.matchMedia("(hover: none), (pointer: coarse)").matches;
  var toast;
  function show(msg) {
    if (!toast) {
      toast = document.createElement("div");
      toast.className = "ac-toast"; toast.setAttribute("role", "status"); toast.setAttribute("aria-live", "polite");
      document.body.appendChild(toast);
    }
    toast.textContent = msg; toast.classList.add("is-on");
    clearTimeout(toast._t); toast._t = setTimeout(function () { toast.classList.remove("is-on"); }, 4000);
  }
  function copy(txt) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(txt).catch(function () {});
    var t = document.createElement("textarea"); t.value = txt; t.style.position = "fixed"; t.style.opacity = "0";
    document.body.appendChild(t); t.select(); try { document.execCommand("copy"); } catch (e) {} t.remove();
  }
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href^="tel:"], a[href^="mailto:"]');
    if (!a) return;
    var href = a.getAttribute("href");
    if (href.indexOf("tel:") === 0) {
      if (touch) return; // téléphone : l'appel se lance normalement
      ev.preventDefault();
      var num = "+352 27 84 94 88";
      copy(num); show("Numéro copié : " + num + ". Appelez-nous du mercredi au samedi, 10 h à 18 h.");
    } else {
      var mail = href.replace("mailto:", "").split("?")[0];
      copy(mail); show("Adresse copiée : " + mail + ". Votre messagerie s'ouvre si elle est configurée.");
    }
  });
})();
