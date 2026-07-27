function toggleMenu(){
    const navLinks = document.getElementById("navLinks");
    navLinks.classList.toggle("active");
}

(function () {
    var s = document.createElement("script");
    s.src = "/static/js/premium-effects.js";
    s.defer = true;
    document.head.appendChild(s);
})();