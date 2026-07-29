(function () {
    "use strict";

    var REDUCED_MOTION = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var FINE_POINTER = window.matchMedia("(pointer: fine)").matches;
    var MOBILE = window.matchMedia("(max-width: 768px)").matches;
    var SESSION_KEY = "premium_loader_seen";

    /* ── Inject page loader immediately ── */
    function injectLoader() {
        if (REDUCED_MOTION || sessionStorage.getItem(SESSION_KEY)) return;

        var loader = document.createElement("div");
        loader.className = "premium-loader";
        loader.id = "premium-loader";
        loader.setAttribute("aria-hidden", "true");
        loader.innerHTML =
            '<div class="premium-loader__logo">Princy<span>Jaat</span></div>' +
            '<div class="premium-loader__ring"></div>' +
            '<div class="premium-loader__bar"><div class="premium-loader__bar-fill"></div></div>';

        document.documentElement.classList.add("premium-loading");
        (document.body || document.documentElement).appendChild(loader);
    }

    injectLoader();

    function hideLoader() {
        var loader = document.getElementById("premium-loader");
        if (!loader) return;
        loader.classList.add("is-hidden");
        document.documentElement.classList.remove("premium-loading");
        sessionStorage.setItem(SESSION_KEY, "1");
        setTimeout(function () {
            if (loader.parentNode) loader.parentNode.removeChild(loader);
        }, 800);
    }

    /* ── Background FX ── */
    function injectBackground() {
        if (document.querySelector(".premium-bg")) return;

        var bg = document.createElement("div");
        bg.className = "premium-bg";
        bg.setAttribute("aria-hidden", "true");
        bg.innerHTML =
            '<div class="premium-bg__mesh"></div>' +
            '<div class="premium-bg__aurora premium-bg__aurora--1"></div>' +
            '<div class="premium-bg__aurora premium-bg__aurora--2"></div>' +
            '<div class="premium-bg__blob premium-bg__blob--1"></div>' +
            '<div class="premium-bg__blob premium-bg__blob--2"></div>' +
            '<div class="premium-bg__blob premium-bg__blob--3"></div>' +
            '<canvas class="premium-bg__particles" aria-hidden="true"></canvas>';

        document.body.insertBefore(bg, document.body.firstChild);
        initParticles(bg.querySelector(".premium-bg__particles"));
    }

    /* ── Canvas particles (GPU-friendly, low count) ── */
    function initParticles(canvas) {
        if (!canvas || REDUCED_MOTION) return;

        var ctx = canvas.getContext("2d");
        var particles = [];
        var count = MOBILE ? 28 : 55;
        var w, h, rafId;

        function resize() {
            w = canvas.width = window.innerWidth;
            h = canvas.height = window.innerHeight;
        }

        function createParticle() {
            return {
                x: Math.random() * w,
                y: Math.random() * h,
                r: Math.random() * 1.8 + 0.4,
                vx: (Math.random() - 0.5) * 0.18,
                vy: (Math.random() - 0.5) * 0.18,
                opacity: Math.random() * 0.45 + 0.15,
                hue: Math.random() > 0.5 ? 190 : 260
            };
        }

        function draw() {
            ctx.clearRect(0, 0, w, h);
            for (var i = 0; i < particles.length; i++) {
                var p = particles[i];
                p.x += p.vx;
                p.y += p.vy;
                if (p.x < 0) p.x = w;
                if (p.x > w) p.x = 0;
                if (p.y < 0) p.y = h;
                if (p.y > h) p.y = 0;

                ctx.beginPath();
                ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
                ctx.fillStyle = "hsla(" + p.hue + ", 90%, 70%, " + p.opacity + ")";
                ctx.fill();
            }
            rafId = requestAnimationFrame(draw);
        }

        resize();
        for (var j = 0; j < count; j++) particles.push(createParticle());

        window.addEventListener("resize", resize, { passive: true });
        draw();

        document.addEventListener("visibilitychange", function () {
            if (document.hidden) {
                cancelAnimationFrame(rafId);
            } else {
                draw();
            }
        });
    }

    /* ── Cursor glow + fading trail ── */
    function initCursor() {
        if (!FINE_POINTER || MOBILE || REDUCED_MOTION) return;

        var glow = document.createElement("div");
        glow.className = "premium-cursor-glow";
        document.body.appendChild(glow);

        var trails = [];
        var maxTrails = 12;
        for (var i = 0; i < maxTrails; i++) {
            var dot = document.createElement("div");
            dot.className = "premium-cursor-trail";
            document.body.appendChild(dot);
            trails.push({ el: dot, x: 0, y: 0, life: 0 });
        }

        var mouseX = 0, mouseY = 0;
        var glowX = 0, glowY = 0;
        var trailIndex = 0;

        document.addEventListener("mousemove", function (e) {
            mouseX = e.clientX;
            mouseY = e.clientY;
            if (!document.body.classList.contains("premium-cursor-active")) {
                document.body.classList.add("premium-cursor-active");
            }

            var t = trails[trailIndex % maxTrails];
            t.x = e.clientX;
            t.y = e.clientY;
            t.life = 1;
            trailIndex++;
        }, { passive: true });

        document.addEventListener("mouseleave", function () {
            document.body.classList.remove("premium-cursor-active");
        });

        function animateCursor() {
            glowX += (mouseX - glowX) * 0.12;
            glowY += (mouseY - glowY) * 0.12;
            glow.style.transform = "translate3d(" + glowX + "px, " + glowY + "px, 0)";

            for (var i = 0; i < trails.length; i++) {
                var tr = trails[i];
                if (tr.life > 0) {
                    tr.life -= 0.045;
                    var scale = tr.life * 1.2;
                    tr.el.style.transform = "translate3d(" + tr.x + "px, " + tr.y + "px, 0) scale(" + scale + ")";
                    tr.el.style.opacity = String(tr.life * 0.7);
                } else {
                    tr.el.style.opacity = "0";
                }
            }
            requestAnimationFrame(animateCursor);
        }
        animateCursor();
    }

    /* ── Scroll reveal ── */
    function initScrollReveal() {
        if (REDUCED_MOTION) return;

        var selectors = [
            "section[id]",
            ".about",
            ".skills",
            ".projects",
            ".journey-section",
            ".cert-showcase-section",
            ".contact",
            ".section-heading",
            ".section-title",
            ".about p",
            ".card",
            ".project-card",
            ".journey-item",
            ".cert-showcase-card",
            ".contact-box",
            ".grid > *",
            ".cert-showcase-grid > *",
            ".journey-timeline > *"
        ];

        var seen = new Set();
        var elements = [];

        selectors.forEach(function (sel) {
            document.querySelectorAll(sel).forEach(function (el) {
                if (seen.has(el)) return;
                if (el.closest(".hero, .landing, header, nav, footer, .premium-loader")) return;
                if (el.style && el.style.animation && el.style.animation.indexOf("slide") !== -1) {
                    return;
                }
                seen.add(el);
                el.classList.add("scroll-reveal");
                elements.push(el);
            });
        });

        elements.forEach(function (el, idx) {
            var delayClass = "scroll-reveal-delay-" + ((idx % 4) + 1);
            el.classList.add(delayClass);
        });

        if (!elements.length) return;

        var observer = new IntersectionObserver(
            function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        entry.target.classList.add("is-visible");
                        observer.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.1, rootMargin: "0px 0px -40px 0px" }
        );

        elements.forEach(function (el) { observer.observe(el); });
    }

    /* ── Magnetic buttons ── */
    function initMagneticButtons() {
        if (!FINE_POINTER || REDUCED_MOTION) return;

        document.querySelectorAll(".btn").forEach(function (btn) {
            btn.classList.add("magnetic-ready");

            btn.addEventListener("mousemove", function (e) {
                var rect = btn.getBoundingClientRect();
                var x = e.clientX - rect.left - rect.width / 2;
                var y = e.clientY - rect.top - rect.height / 2;
                btn.style.transform = "translate3d(" + (x * 0.18) + "px, " + (y * 0.18) + "px, 0) translateY(-3px) scale(1.02)";
            });

            btn.addEventListener("mouseleave", function () {
                btn.style.transform = "";
            });
        });
    }

    /* ── Page transitions (all same-origin nav links) ── */
    function initPageTransitions() {
        if (REDUCED_MOTION) return;

        document.body.classList.add("premium-page-enter");

        document.querySelectorAll("a[href]").forEach(function (link) {
            link.addEventListener("click", function (e) {
                var href = link.getAttribute("href");
                if (
                    !href ||
                    href.charAt(0) === "#" ||
                    link.target === "_blank" ||
                    link.hasAttribute("download") ||
                    e.ctrlKey || e.metaKey || e.shiftKey
                ) return;

                var url;
                try {
                    url = new URL(link.href, window.location.origin);
                } catch (err) {
                    return;
                }

                if (url.origin !== window.location.origin) return;
                if (url.pathname === window.location.pathname && url.hash) return;

                e.preventDefault();
                document.body.classList.remove("premium-page-enter");
                document.body.classList.add("premium-page-leaving", "page-leaving");

                setTimeout(function () {
                    window.location.href = link.href;
                }, 340);
            });
        });

        window.addEventListener("pageshow", function (e) {
            document.body.classList.remove("premium-page-leaving", "page-leaving");
            if (!document.body.classList.contains("premium-page-enter")) {
                document.body.classList.add("premium-page-enter");
            }
        });
    }

    function initPageLoadAnimations() {
        if (REDUCED_MOTION) return;

        var hero = document.querySelector(".hero, .portfolio-hero, .hero-content");
        if (hero) {
            hero.classList.add("is-ready");
        }

        document.querySelectorAll(".hero-buttons .btn, .hero .btn, .portfolio-hero .hero-buttons .btn").forEach(function (btn, idx) {
            btn.style.animationDelay = (0.12 + idx * 0.08) + "s";
            btn.classList.add("is-ready");
        });
    }

    function initNavActiveState() {
        var links = Array.prototype.slice.call(document.querySelectorAll(".nav-links a[href^='#']"));
        var sections = links.map(function (link) {
            return document.querySelector(link.getAttribute("href"));
        }).filter(Boolean);

        if (!sections.length) return;

        var activeLink = function (id) {
            links.forEach(function (link) {
                var isActive = link.getAttribute("href") === "#" + id;
                link.classList.toggle("active", isActive);
            });
        };

        var observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    activeLink(entry.target.id);
                }
            });
        }, { threshold: 0.28, rootMargin: "-20% 0px -50% 0px" });

        sections.forEach(function (section) {
            observer.observe(section);
        });
    }

    function initCountUps() {
        if (REDUCED_MOTION) return;

        var targets = document.querySelectorAll("[data-count], [data-target], .counter, .stat-number");
        if (!targets.length) return;

        var observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (!entry.isIntersecting) return;
                var el = entry.target;
                var target = parseFloat(el.getAttribute("data-count") || el.getAttribute("data-target") || el.textContent.replace(/[^0-9.]/g, ""));
                if (Number.isNaN(target)) return;

                var duration = 1400;
                var start = null;
                function tick(ts) {
                    if (!start) start = ts;
                    var progress = Math.min(1, (ts - start) / duration);
                    var eased = 1 - Math.pow(1 - progress, 3);
                    var value = target * eased;
                    el.textContent = Math.round(value).toString();
                    if (progress < 1) {
                        requestAnimationFrame(tick);
                    }
                }

                requestAnimationFrame(tick);
                observer.unobserve(el);
            });
        }, { threshold: 0.6 });

        targets.forEach(function (el) { observer.observe(el); });
    }

    /* ── Init ── */
    function init() {
        document.body.classList.add("premium-fx");
        injectBackground();
        initCursor();
        initScrollReveal();
        initMagneticButtons();
        initPageTransitions();
        initPageLoadAnimations();
        initNavActiveState();
        initCountUps();

        if (document.getElementById("premium-loader")) {
            if (document.readyState === "complete") {
                setTimeout(hideLoader, 900);
            } else {
                window.addEventListener("load", function () {
                    setTimeout(hideLoader, 900);
                });
            }
        }
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", init);
    } else {
        init();
    }
})();
/* ========================================================================
 * Premium Portfolio FX – Advanced Behaviors
 *  1. Scroll progress bar (top) + throttle via rAF
 *  2. Back-to-top floating button
 *  3. 3D tilt for cards + hover ripple shine
 *  4. Floating profile image – cursor reactive tilt + glow-ring injection
 *  5. Hero parallax (text vs. image differential depth)
 *  6. Animated gradient icon pulses on section hover
 * ====================================================================== */
(function () {
    "use strict";

    var REDUCED_MOTION = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var FINE_POINTER   = window.matchMedia("(pointer: fine)").matches;
    var MOBILE         = window.matchMedia("(max-width: 768px)").matches;
    var TILT_MAX       = 14;   // degrees
    var TILT_EASE      = REDUCED_MOTION ? 1 : 0.16;

    /* ────────────────────────────────────────────────────
     * 1. SCROLL PROGRESS INDICATOR
     * ────────────────────────────────────────────────── */
    function injectScrollIndicator() {
        if (document.querySelector(".premium-scroll-indicator")) return;
        var el = document.createElement("div");
        el.className = "premium-scroll-indicator";
        el.setAttribute("aria-hidden", "true");
        el.innerHTML = '<div class="premium-scroll-indicator__fill"></div>';
        document.body.insertBefore(el, document.body.firstChild);
    }

    function updateScrollIndicator() {
        var fill = document.querySelector(".premium-scroll-indicator__fill");
        if (!fill) return;
        var doc = document.documentElement;
        var scrolled = doc.scrollTop || document.body.scrollTop;
        var height   = (doc.scrollHeight - doc.clientHeight) || 1;
        var pct      = Math.min(100, Math.max(0, (scrolled / height) * 100));
        fill.style.width = pct.toFixed(2) + "%";
    }

    /* ────────────────────────────────────────────────────
     * 2. BACK-TO-TOP BUTTON
     * ────────────────────────────────────────────────── */
    function injectBackToTop() {
        if (document.querySelector(".premium-back-to-top")) return;
        var btn = document.createElement("button");
        btn.type = "button";
        btn.className = "premium-back-to-top";
        btn.setAttribute("aria-label", "Back to top");
        btn.innerHTML = '<i class="ri-arrow-up-s-line"></i>';
        btn.addEventListener("click", function () {
            if (REDUCED_MOTION) {
                window.scrollTo(0, 0);
            } else {
                window.scrollTo({ top: 0, behavior: "smooth" });
            }
        });
        document.body.appendChild(btn);
    }

    function updateBackToTop() {
        var btn = document.querySelector(".premium-back-to-top");
        if (!btn) return;
        if (window.scrollY > 480) {
            btn.classList.add("is-visible");
        } else {
            btn.classList.remove("is-visible");
        }
    }

    /* ────────────────────────────────────────────────────
     * 3. 3D TILT EFFECT FOR CARDS
     * ────────────────────────────────────────────────── */
    function init3DTilt() {
        if (!FINE_POINTER || MOBILE || REDUCED_MOTION) return;

        var selectors = [
            ".card",
            ".project-card",
            ".journey-card",
            ".cert-showcase-card",
            ".contact-box"
        ];

        var cards = [];
        selectors.forEach(function (sel) {
            document.querySelectorAll(sel).forEach(function (el) {
                if (!el.__tiltBound) {
                    el.__tiltBound = true;
                    bindTilt(el);
                    cards.push(el);
                }
            });
        });
    }

    function bindTilt(el) {
        var rect  = null;
        var rx    = 0, ry    = 0;   // current rotation
        var tx    = 0, ty    = 0;   // target rotation
        var rafId = 0;
        var hovering = false;

        function onEnter() {
            hovering = true;
            rect = el.getBoundingClientRect();
            el.style.willChange = "transform";
        }

        function onMove(e) {
            if (!rect) rect = el.getBoundingClientRect();
            var px = (e.clientX - rect.left) / rect.width;   // 0..1
            var py = (e.clientY - rect.top)  / rect.height;  // 0..1
            tx = (0.5 - py) * TILT_MAX * 2;                  // rotateX
            ty = (px - 0.5) * TILT_MAX * 2;                  // rotateY

            if (!rafId) loop();
        }

        function onLeave() {
            hovering = false;
            tx = 0; ty = 0;
            if (!rafId) loop();
        }

        function loop() {
            rx += (tx - rx) * TILT_EASE;
            ry += (ty - ry) * TILT_EASE;

            var done = Math.abs(tx - rx) < 0.05 && Math.abs(ty - ry) < 0.05;
            if (done && !hovering) {
                el.style.transform = "";
                el.style.willChange = "auto";
                rafId = 0;
                return;
            }

            el.style.transform =
                "perspective(1000px) rotateX(" + rx.toFixed(3) + "deg) " +
                "rotateY(" + ry.toFixed(3) + "deg) " +
                "translateZ(0)";
            rafId = requestAnimationFrame(loop);
        }

        el.addEventListener("mouseenter", onEnter, { passive: true });
        el.addEventListener("mousemove",  onMove,  { passive: true });
        el.addEventListener("mouseleave", onLeave, { passive: true });
    }

    /* ────────────────────────────────────────────────────
     * 4. FLOATING PROFILE IMAGE – CURSOR INTERACTION
     * ────────────────────────────────────────────────── */
    function initHeroImage() {
        var heroHost = document.querySelector(".hero-image, .hero-image-wrapper");
        if (!heroHost) return;

        if (!heroHost.querySelector(".glow-ring")) {
            var ring = document.createElement("div");
            ring.className = "glow-ring";
            ring.setAttribute("aria-hidden", "true");
            heroHost.insertBefore(ring, heroHost.firstChild);
        }

        if (!FINE_POINTER || MOBILE || REDUCED_MOTION) return;

        var img  = heroHost.querySelector("img");
        var rect = null;
        var cx = 0, cy = 0;  // current
        var tx = 0, ty = 0;  // target
        var crx = 0, cry = 0;
        var trx = 0, _try = 0;
        var rafId = 0;
        var hovering = false;

        function onEnter() {
            hovering = true;
            rect = heroHost.getBoundingClientRect();
            if (img) img.style.willChange = "transform";
        }

        function onMove(e) {
            if (!rect) rect = heroHost.getBoundingClientRect();
            var px = (e.clientX - rect.left) / rect.width  - 0.5;
            var py = (e.clientY - rect.top)  / rect.height - 0.5;
            tx   = px * 16;        // translate px
            ty   = py * 16;
            trx  = -py * 10;       // rotate deg (tilt opposite)
            _try =  px * 10;

            if (!rafId) loop();
        }

        function onLeave() {
            hovering = false;
            tx = 0; ty = 0; trx = 0; _try = 0;
            if (!rafId) loop();
        }

        function loop() {
            cx  += (tx   - cx)  * 0.14;
            cy  += (ty   - cy)  * 0.14;
            crx += (trx  - crx) * 0.14;
            cry += (_try - cry) * 0.14;

            var done =
                Math.abs(tx - cx)   < 0.05 &&
                Math.abs(ty - cy)   < 0.05 &&
                Math.abs(trx - crx) < 0.05 &&
                Math.abs(_try - cry) < 0.05;

            if (done && !hovering) {
                if (img) {
                    img.style.transform = "";
                    img.style.willChange = "auto";
                }
                rafId = 0;
                return;
            }

            if (img) {
                img.style.transform =
                    "translate3d(" + cx.toFixed(2) + "px, " + cy.toFixed(2) + "px, 0) " +
                    "rotateX(" + crx.toFixed(2) + "deg) " +
                    "rotateY(" + cry.toFixed(2) + "deg) " +
                    "scale(1.02)";
            }
            rafId = requestAnimationFrame(loop);
        }

        heroHost.addEventListener("mouseenter", onEnter, { passive: true });
        heroHost.addEventListener("mousemove",  onMove,  { passive: true });
        heroHost.addEventListener("mouseleave", onLeave, { passive: true });
    }

    /* ────────────────────────────────────────────────────
     * 5. HERO PARALLAX (differential depth on scroll)
     * ────────────────────────────────────────────────── */
    var parallaxState = {
        heroText:  null,
        heroImage: null,
        hero:      null,
        rafId:     0,
        scroll:    0,
        tick:      function () {
            var s = parallaxState.scroll;
            if (parallaxState.heroText) {
                parallaxState.heroText.style.transform  =
                    "translate3d(0, " + (s * 0.12).toFixed(2) + "px, 0)";
            }
            if (parallaxState.heroImage) {
                parallaxState.heroImage.style.transform =
                    "translate3d(0, " + (s * 0.20).toFixed(2) + "px, 0)";
            }
            parallaxState.rafId = 0;
        }
    };

    function initHeroParallax() {
        if (REDUCED_MOTION || MOBILE) return;
        parallaxState.hero      = document.querySelector(".hero");
        parallaxState.heroText  = document.querySelector(".hero-text");
        parallaxState.heroImage = document.querySelector(".hero-image");
        if (!parallaxState.hero) return;
    }

    function updateHeroParallax() {
        if (REDUCED_MOTION || MOBILE || !parallaxState.hero) return;

        var heroBottom = parallaxState.hero.offsetTop + parallaxState.hero.offsetHeight;
        var y = window.scrollY;

        if (y < heroBottom) {
            parallaxState.scroll = y;
            if (!parallaxState.rafId) {
                parallaxState.rafId = requestAnimationFrame(parallaxState.tick);
            }
        } else {
            /* reset once hero is offscreen */
            if (parallaxState.heroText)  parallaxState.heroText.style.transform  = "";
            if (parallaxState.heroImage) parallaxState.heroImage.style.transform = "";
        }
    }

    /* ────────────────────────────────────────────────────
     * 6. ICON ANIMATION PULSE (on section hover)
     * ────────────────────────────────────────────────── */
    function initIconPulses() {
        if (REDUCED_MOTION) return;
        var icons = document.querySelectorAll(
            ".journey-icon i, .card i, .project-card i, .cert-card-icon i, .btn i"
        );
        icons.forEach(function (icon) {
            var parent = icon.closest(".journey-card, .card, .project-card, .cert-showcase-card, .btn");
            if (!parent) return;
            parent.addEventListener("mouseenter", function () {
                icon.style.transition = "transform 0.5s cubic-bezier(0.34,1.56,0.64,1)";
                icon.style.transform  = "scale(1.18) rotate(-6deg)";
                setTimeout(function () {
                    icon.style.transform = "scale(1) rotate(0)";
                }, 500);
            }, { passive: true });
        });
    }

    /* ────────────────────────────────────────────────────
     * SCROLL THROTTLE – single rAF loop drives all
     * scroll-dependent listeners
     * ────────────────────────────────────────────────── */
    var scrollRaf = 0;
    var headerEl  = null;

    function onScrollThrottled() {
        if (!scrollRaf) {
            scrollRaf = requestAnimationFrame(function () {
                updateScrollIndicator();
                updateBackToTop();
                updateHeroParallax();

                if (!headerEl) headerEl = document.querySelector("header");
                if (headerEl) {
                    if (window.scrollY > 40) headerEl.classList.add("scrolled");
                    else                    headerEl.classList.remove("scrolled");
                }

                scrollRaf = 0;
            });
        }
    }

    /* ────────────────────────────────────────────────────
     * INIT
     * ────────────────────────────────────────────────── */
    function initAdvanced() {
        injectScrollIndicator();
        injectBackToTop();
        init3DTilt();
        initHeroImage();
        initHeroParallax();
        initIconPulses();

        /* fire once to set initial state */
        updateScrollIndicator();
        updateBackToTop();

        window.addEventListener("scroll", onScrollThrottled, { passive: true });
        window.addEventListener("resize", onScrollThrottled, { passive: true });
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", initAdvanced);
    } else {
        initAdvanced();
    }
})();
/* =====================================================
   PREMIUM BACKGROUND PARTICLES
   Shared by Home and Portfolio pages
===================================================== */

document.addEventListener("DOMContentLoaded", () => {
    const canvas = document.getElementById("portfolioParticles");

    if (!canvas) return;

    const reducedMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches;

    const touchDevice =
        window.matchMedia("(hover: none)").matches ||
        window.innerWidth <= 768;

    if (reducedMotion || touchDevice) {
        canvas.style.display = "none";
        return;
    }

    const context = canvas.getContext("2d");

    if (!context) return;

    let width = 0;
    let height = 0;
    let animationFrame = null;

    const pointer = {
        x: window.innerWidth / 2,
        y: window.innerHeight / 2,
        active: false
    };

    const particles = [];
    const ambientParticles = [];

    const colours = [
        "56, 189, 248",
        "37, 99, 235",
        "124, 58, 237",
        "168, 85, 247",
        "34, 211, 238",
        "244, 114, 182"
    ];

    function resizeCanvas() {
        const pixelRatio = Math.min(
            window.devicePixelRatio || 1,
            2
        );

        width = window.innerWidth;
        height = window.innerHeight;

        canvas.width = width * pixelRatio;
        canvas.height = height * pixelRatio;

        canvas.style.width = `${width}px`;
        canvas.style.height = `${height}px`;

        context.setTransform(
            pixelRatio,
            0,
            0,
            pixelRatio,
            0,
            0
        );
    }

    function createAmbientParticles() {
        ambientParticles.length = 0;

        const amount = Math.min(
            Math.floor(width / 45),
            34
        );

        for (let index = 0; index < amount; index += 1) {
            ambientParticles.push({
                x: Math.random() * width,
                y: Math.random() * height,
                radius: Math.random() * 2 + 0.7,
                speedX: (Math.random() - 0.5) * 0.18,
                speedY: (Math.random() - 0.5) * 0.18,
                opacity: Math.random() * 0.28 + 0.08,
                colour:
                    colours[
                        Math.floor(Math.random() * colours.length)
                    ]
            });
        }
    }

    function addCursorParticle(x, y) {
        particles.push({
            x,
            y,
            radius: Math.random() * 16 + 8,
            opacity: Math.random() * 0.18 + 0.12,
            decay: Math.random() * 0.008 + 0.009,
            speedX: (Math.random() - 0.5) * 0.7,
            speedY: (Math.random() - 0.5) * 0.7,
            colour:
                colours[
                    Math.floor(Math.random() * colours.length)
                ]
        });

        if (particles.length > 45) {
            particles.shift();
        }
    }

    function drawAmbientParticles() {
        ambientParticles.forEach((particle) => {
            particle.x += particle.speedX;
            particle.y += particle.speedY;

            if (particle.x < -10) particle.x = width + 10;
            if (particle.x > width + 10) particle.x = -10;

            if (particle.y < -10) particle.y = height + 10;
            if (particle.y > height + 10) particle.y = -10;

            context.beginPath();

            context.fillStyle =
                `rgba(${particle.colour}, ${particle.opacity})`;

            context.arc(
                particle.x,
                particle.y,
                particle.radius,
                0,
                Math.PI * 2
            );

            context.fill();
        });
    }

    function drawCursorParticles() {
        for (
            let index = particles.length - 1;
            index >= 0;
            index -= 1
        ) {
            const particle = particles[index];

            particle.x += particle.speedX;
            particle.y += particle.speedY;

            particle.radius += 0.18;
            particle.opacity -= particle.decay;

            if (particle.opacity <= 0) {
                particles.splice(index, 1);
                continue;
            }

            const gradient = context.createRadialGradient(
                particle.x,
                particle.y,
                0,
                particle.x,
                particle.y,
                particle.radius
            );

            gradient.addColorStop(
                0,
                `rgba(${particle.colour}, ${particle.opacity})`
            );

            gradient.addColorStop(
                1,
                `rgba(${particle.colour}, 0)`
            );

            context.fillStyle = gradient;

            context.beginPath();

            context.arc(
                particle.x,
                particle.y,
                particle.radius,
                0,
                Math.PI * 2
            );

            context.fill();
        }
    }

    function animateParticles() {
        context.clearRect(0, 0, width, height);

        drawAmbientParticles();
        drawCursorParticles();

        animationFrame =
            window.requestAnimationFrame(animateParticles);
    }

    let lastParticleTime = 0;

    window.addEventListener(
        "pointermove",
        (event) => {
            pointer.x = event.clientX;
            pointer.y = event.clientY;
            pointer.active = true;

            const currentTime = performance.now();

            if (currentTime - lastParticleTime > 18) {
                addCursorParticle(pointer.x, pointer.y);
                lastParticleTime = currentTime;
            }
        },
        {
            passive: true
        }
    );

    window.addEventListener(
        "pointerleave",
        () => {
            pointer.active = false;
        }
    );

    window.addEventListener(
        "resize",
        () => {
            resizeCanvas();
            createAmbientParticles();
        }
    );

    resizeCanvas();
    createAmbientParticles();
    animateParticles();

    window.addEventListener("beforeunload", () => {
        if (animationFrame) {
            window.cancelAnimationFrame(animationFrame);
        }
    });
});