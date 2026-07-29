document.addEventListener("DOMContentLoaded", () => {
    const memories = Array.isArray(window.PAGE_MEMORIES)
        ? window.PAGE_MEMORIES
        : [];

    const cards = document.querySelectorAll(".memory-card");

    const lightbox = document.getElementById("memoryLightbox");
    const image = document.getElementById("memoryLightboxImage");
    const caption = document.getElementById("memoryLightboxCaption");
    const counter = document.getElementById("memoryLightboxCounter");

    const closeButton = document.getElementById(
        "memoryLightboxClose"
    );

    const previousButton = document.getElementById(
        "memoryLightboxPrev"
    );

    const nextButton = document.getElementById(
        "memoryLightboxNext"
    );

    let currentIndex = 0;

    function updateLightbox() {
        const currentMemory = memories[currentIndex];

        if (!currentMemory) return;

        image.src = currentMemory.src;
        image.alt = currentMemory.caption;

        caption.textContent = currentMemory.caption;
        counter.textContent =
            `${currentIndex + 1} / ${memories.length}`;
    }

    function openLightbox(index) {
        if (!memories.length) return;

        currentIndex = index;
        updateLightbox();

        lightbox.classList.add("is-open");
        lightbox.setAttribute("aria-hidden", "false");

        document.body.style.overflow = "hidden";
    }

    function closeLightbox() {
        lightbox.classList.remove("is-open");
        lightbox.setAttribute("aria-hidden", "true");

        document.body.style.overflow = "";
    }

    function previousMemory() {
        currentIndex =
            (currentIndex - 1 + memories.length)
            % memories.length;

        updateLightbox();
    }

    function nextMemory() {
        currentIndex =
            (currentIndex + 1)
            % memories.length;

        updateLightbox();
    }

    cards.forEach((card, index) => {
        const button = card.querySelector(
            ".memory-open-button"
        );

        button?.addEventListener("click", () => {
            openLightbox(index);
        });
    });

    closeButton?.addEventListener(
        "click",
        closeLightbox
    );

    previousButton?.addEventListener(
        "click",
        previousMemory
    );

    nextButton?.addEventListener(
        "click",
        nextMemory
    );

    lightbox?.addEventListener("click", (event) => {
        if (event.target === lightbox) {
            closeLightbox();
        }
    });

    document.addEventListener("keydown", (event) => {
        if (!lightbox?.classList.contains("is-open")) {
            return;
        }

        if (event.key === "Escape") {
            closeLightbox();
        }

        if (event.key === "ArrowLeft") {
            previousMemory();
        }

        if (event.key === "ArrowRight") {
            nextMemory();
        }
    });
});