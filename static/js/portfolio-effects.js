"use strict";

document.addEventListener("DOMContentLoaded", () => {
    initializeCursorEffects();
    initializeTiltCards();
    initializeMagneticButtons();
    initializeScrollReveal();
    initializeTypingAnimation();
    initializeHeroImageEffect();
});

/* ==================================================
   CURSOR, SPOTLIGHT AND SPARKS
================================================== */

function initializeCursorEffects() {
    const cursor = document.getElementById("fireCursor");
    const spotlight = document.getElementById("cursorSpotlight");

    if (!cursor || !spotlight) {
        return;
    }

    if (window.matchMedia("(pointer: coarse)").matches) {
        cursor.style.display = "none";
        spotlight.style.display = "none";
        return;
    }

    let cursorX = window.innerWidth / 2;
    let cursorY = window.innerHeight / 2;

    let renderedX = cursorX;
    let renderedY = cursorY;

    let lastSparkTime = 0;

    document.addEventListener("mousemove", (event) => {
        cursorX = event.clientX;
        cursorY = event.clientY;

        spotlight.style.left = `${cursorX}px`;
        spotlight.style.top = `${cursorY}px`;
        spotlight.style.opacity = "1";

        const now = performance.now();

        if (now - lastSparkTime > 34) {
            createSpark(cursorX, cursorY);
            lastSparkTime = now;
        }
    });

    document.addEventListener("mouseleave", () => {
        cursor.style.opacity = "0";
        spotlight.style.opacity = "0";
    });

    document.addEventListener("mouseenter", () => {
        cursor.style.opacity = "1";
        spotlight.style.opacity = "1";
    });

    const interactiveElements = document.querySelectorAll(
        "a, button, .tilt-card, input, textarea, select"
    );

    interactiveElements.forEach((element) => {
        element.addEventListener("mouseenter", () => {
            cursor.classList.add("cursor-hover");
        });

        element.addEventListener("mouseleave", () => {
            cursor.classList.remove("cursor-hover");
        });
    });

    function renderCursor() {
        renderedX += (cursorX - renderedX) * 0.2;
        renderedY += (cursorY - renderedY) * 0.2;

        cursor.style.left = `${renderedX}px`;
        cursor.style.top = `${renderedY}px`;

        requestAnimationFrame(renderCursor);
    }

    renderCursor();
}

function createSpark(x, y) {
    const spark = document.createElement("span");
    spark.className = "cursor-spark";

    const randomX = (Math.random() - 0.5) * 46;
    const randomY = -16 - Math.random() * 42;

    spark.style.left = `${x}px`;
    spark.style.top = `${y}px`;

    spark.style.setProperty("--spark-x", `${randomX}px`);
    spark.style.setProperty("--spark-y", `${randomY}px`);

    spark.style.width = `${4 + Math.random() * 5}px`;
    spark.style.height = spark.style.width;

    document.body.appendChild(spark);

    window.setTimeout(() => {
        spark.remove();
    }, 800);
}

/* ==================================================
   3D TILT CARDS
================================================== */

function initializeTiltCards() {
    const cards = document.querySelectorAll(".tilt-card");

    cards.forEach((card) => {
        card.addEventListener("mousemove", (event) => {
            const rect = card.getBoundingClientRect();

            const mouseX = event.clientX - rect.left;
            const mouseY = event.clientY - rect.top;

            const centerX = rect.width / 2;
            const centerY = rect.height / 2;

            const rotateX = ((mouseY - centerY) / centerY) * -4;
            const rotateY = ((mouseX - centerX) / centerX) * 4;

            card.style.setProperty("--mouse-x", `${mouseX}px`);
            card.style.setProperty("--mouse-y", `${mouseY}px`);

            card.style.transform = `
                perspective(1000px)
                rotateX(${rotateX}deg)
                rotateY(${rotateY}deg)
                translateY(-7px)
            `;
        });

        card.addEventListener("mouseleave", () => {
            card.style.transform = `
                perspective(1000px)
                rotateX(0deg)
                rotateY(0deg)
                translateY(0)
            `;
        });
    });
}

/* ==================================================
   MAGNETIC BUTTONS
================================================== */

function initializeMagneticButtons() {
    const buttons = document.querySelectorAll(".magnetic-button");

    buttons.forEach((button) => {
        button.addEventListener("mousemove", (event) => {
            const rect = button.getBoundingClientRect();

            const offsetX =
                event.clientX - rect.left - rect.width / 2;

            const offsetY =
                event.clientY - rect.top - rect.height / 2;

            button.style.transform = `
                translate(
                    ${offsetX * 0.16}px,
                    ${offsetY * 0.16}px
                )
            `;
        });

        button.addEventListener("mouseleave", () => {
            button.style.transform = "translate(0, 0)";
        });
    });
}

/* ==================================================
   SCROLL REVEAL
================================================== */

function initializeScrollReveal() {
    const elements = document.querySelectorAll(".scroll-reveal");

    if (!("IntersectionObserver" in window)) {
        elements.forEach((element) => {
            element.classList.add("is-visible");
        });

        return;
    }

    const observer = new IntersectionObserver(
        (entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    observer.unobserve(entry.target);
                }
            });
        },
        {
            threshold: 0.14,
            rootMargin: "0px 0px -50px 0px"
        }
    );

    elements.forEach((element, index) => {
        element.style.transitionDelay =
            `${Math.min(index * 45, 250)}ms`;

        observer.observe(element);
    });
}

/* ==================================================
   TYPING EFFECT
================================================== */

function initializeTypingAnimation() {
    const typingElement = document.querySelector(".typing-text");

    if (!typingElement) {
        return;
    }

    const words = typingElement.dataset.words
        .split(",")
        .map((word) => word.trim())
        .filter(Boolean);

    if (words.length === 0) {
        return;
    }

    let wordIndex = 0;
    let characterIndex = 0;
    let isDeleting = false;

    function type() {
        const currentWord = words[wordIndex];

        if (isDeleting) {
            characterIndex -= 1;
        } else {
            characterIndex += 1;
        }

        typingElement.textContent = currentWord.slice(
            0,
            characterIndex
        );

        let delay = isDeleting ? 45 : 85;

        if (!isDeleting && characterIndex === currentWord.length) {
            isDeleting = true;
            delay = 1400;
        } else if (isDeleting && characterIndex === 0) {
            isDeleting = false;
            wordIndex = (wordIndex + 1) % words.length;
            delay = 350;
        }

        window.setTimeout(type, delay);
    }

    type();
}

/* ==================================================
   HERO IMAGE CURSOR REACTION
================================================== */

function initializeHeroImageEffect() {
    const imageContainer = document.querySelector(".floating-image");

    if (!imageContainer) {
        return;
    }

    imageContainer.addEventListener("mousemove", (event) => {
        const rect = imageContainer.getBoundingClientRect();

        const x =
            (event.clientX - rect.left) / rect.width - 0.5;

        const y =
            (event.clientY - rect.top) / rect.height - 0.5;

        imageContainer.style.transform = `
            translateY(-7px)
            perspective(900px)
            rotateX(${y * -7}deg)
            rotateY(${x * 7}deg)
        `;
    });

    imageContainer.addEventListener("mouseleave", () => {
        imageContainer.style.transform = "";
    });
}