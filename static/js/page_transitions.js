document.addEventListener("DOMContentLoaded", function () {
    const revealElements = document.querySelectorAll(".reveal");

    const observer = new IntersectionObserver(
        function (entries, revealObserver) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add("active");
                    revealObserver.unobserve(entry.target);
                }
            });
        },
        {
            threshold: 0.12
        }
    );

    revealElements.forEach(function (element) {
        observer.observe(element);
    });

    const transitionLinks = document.querySelectorAll(
        ".transition-back, .page-transition-link"
    );

    transitionLinks.forEach(function (link) {
        link.addEventListener("click", function (event) {
            const destination = this.href;

            if (
                !destination ||
                this.target === "_blank" ||
                event.ctrlKey ||
                event.metaKey
            ) {
                return;
            }

            event.preventDefault();

            document.body.classList.add("page-leaving");

            setTimeout(function () {
                window.location.href = destination;
            }, 330);
        });
    });
});

window.addEventListener("pageshow", function () {
    document.body.classList.remove("page-leaving");
});