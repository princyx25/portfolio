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
            "section .section-title",
            "section .section-heading",
            "section .cert-showcase-heading",
            ".about p",
            ".card",
            ".project-card",
            ".journey-item",
            ".cert-showcase-card",
            ".contact-box",
            ".grid > *",
            ".cert-showcase-grid > *",
            ".journey-timeline > *",
            ".learn-hero",
            ".scraping-hero",
            ".dataset-page h1",
            ".project-showcase > *",
            ".scraping-grid > *",
            ".website-grid > *"
        ];

        var seen = new Set();
        var elements = [];

        selectors.forEach(function (sel) {
            document.querySelectorAll(sel).forEach(function (el) {
                if (seen.has(el) || el.closest(".hero, .landing")) return;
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

    /* ── Init ── */
    function init() {
        document.body.classList.add("premium-fx");
        injectBackground();
        initCursor();
        initScrollReveal();
        initMagneticButtons();
        initPageTransitions();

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
window.addEventListener("scroll", () => {

    const header=document.querySelector("header");

    if(!header) return;

    if(window.scrollY>40){

        header.classList.add("scrolled");

    }else{

        header.classList.remove("scrolled");

    }

});