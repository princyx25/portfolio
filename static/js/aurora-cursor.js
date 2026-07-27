(() => {
    "use strict";

    const canvas = document.getElementById("auroraCursorCanvas");

    if (!canvas) {
        console.warn("Aurora cursor canvas was not found.");
        return;
    }

    const context = canvas.getContext("2d");

    if (!context) {
        console.warn("Canvas is not supported.");
        return;
    }

    const reduceMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches;

    const isTouchDevice =
        "ontouchstart" in window ||
        navigator.maxTouchPoints > 0 ||
        window.innerWidth <= 768;

    if (reduceMotion || isTouchDevice) {
        canvas.style.display = "none";
        return;
    }

    const SETTINGS = {
        maximumParticles: 70,
        spawnDistance: 7,
        connectionDistance: 105,
        mouseConnectionDistance: 145,
        particleLife: 72,
        auroraLife: 42
    };

    const colours = [
        { r: 59, g: 130, b: 246 },  // blue
        { r: 124, g: 58, b: 237 },  // purple
        { r: 6, g: 182, b: 212 },   // cyan
        { r: 236, g: 72, b: 153 }   // pink
    ];

    let width = window.innerWidth;
    let height = window.innerHeight;
    let pixelRatio = Math.min(window.devicePixelRatio || 1, 2);

    const mouse = {
        x: width / 2,
        y: height / 2,
        previousX: width / 2,
        previousY: height / 2,
        visible: false,
        moving: false
    };

    let particles = [];
    let auroraPoints = [];
    let animationFrameId = null;
    let lastSpawnX = mouse.x;
    let lastSpawnY = mouse.y;
    let movementTimer = null;

    function resizeCanvas() {
        width = window.innerWidth;
        height = window.innerHeight;
        pixelRatio = Math.min(window.devicePixelRatio || 1, 2);

        canvas.width = width * pixelRatio;
        canvas.height = height * pixelRatio;
        canvas.style.width = `${width}px`;
        canvas.style.height = `${height}px`;

        context.setTransform(pixelRatio, 0, 0, pixelRatio, 0, 0);
    }

    function randomBetween(minimum, maximum) {
        return Math.random() * (maximum - minimum) + minimum;
    }

    function getRandomColour() {
        return colours[Math.floor(Math.random() * colours.length)];
    }

    function distanceBetween(firstX, firstY, secondX, secondY) {
        const horizontalDistance = secondX - firstX;
        const verticalDistance = secondY - firstY;

        return Math.sqrt(
            horizontalDistance * horizontalDistance +
            verticalDistance * verticalDistance
        );
    }

    class Particle {
        constructor(x, y, movementStrength = 1) {
            this.x = x + randomBetween(-8, 8);
            this.y = y + randomBetween(-8, 8);

            this.velocityX =
                randomBetween(-0.65, 0.65) * movementStrength;

            this.velocityY =
                randomBetween(-0.75, 0.35) * movementStrength;

            this.size = randomBetween(1.5, 4);
            this.life = SETTINGS.particleLife;
            this.maximumLife = this.life;
            this.colour = getRandomColour();
            this.sparkle = Math.random() > 0.68;
            this.rotation = randomBetween(0, Math.PI * 2);
            this.rotationSpeed = randomBetween(-0.05, 0.05);
        }

        update() {
            this.x += this.velocityX;
            this.y += this.velocityY;

            this.velocityX *= 0.985;
            this.velocityY *= 0.985;

            this.velocityY -= 0.003;

            this.rotation += this.rotationSpeed;
            this.life -= 1;
        }

        draw() {
            const opacity = Math.max(0, this.life / this.maximumLife);
            const { r, g, b } = this.colour;

            context.save();

            context.globalAlpha = opacity;
            context.shadowBlur = this.sparkle ? 18 : 12;
            context.shadowColor = `rgba(${r}, ${g}, ${b}, ${opacity})`;

            if (this.sparkle) {
                this.drawSparkle(r, g, b, opacity);
            } else {
                context.beginPath();
                context.arc(this.x, this.y, this.size, 0, Math.PI * 2);
                context.fillStyle =
                    `rgba(${r}, ${g}, ${b}, ${opacity})`;
                context.fill();
            }

            context.restore();
        }

        drawSparkle(red, green, blue, opacity) {
            const sparkleSize = this.size * 2.2;

            context.translate(this.x, this.y);
            context.rotate(this.rotation);

            context.beginPath();
            context.moveTo(0, -sparkleSize);
            context.lineTo(sparkleSize * 0.25, -sparkleSize * 0.25);
            context.lineTo(sparkleSize, 0);
            context.lineTo(sparkleSize * 0.25, sparkleSize * 0.25);
            context.lineTo(0, sparkleSize);
            context.lineTo(-sparkleSize * 0.25, sparkleSize * 0.25);
            context.lineTo(-sparkleSize, 0);
            context.lineTo(-sparkleSize * 0.25, -sparkleSize * 0.25);
            context.closePath();

            context.fillStyle =
                `rgba(${red}, ${green}, ${blue}, ${opacity})`;

            context.fill();
        }

        get isAlive() {
            return this.life > 0;
        }
    }

    class AuroraPoint {
        constructor(x, y, speed) {
            this.x = x;
            this.y = y;
            this.size = Math.min(30, 13 + speed * 0.22);
            this.life = SETTINGS.auroraLife;
            this.maximumLife = this.life;
            this.colour = getRandomColour();
        }

        update() {
            this.size *= 1.025;
            this.life -= 1;
        }

        draw() {
            const opacity =
                Math.max(0, this.life / this.maximumLife) * 0.22;

            const { r, g, b } = this.colour;

            const gradient = context.createRadialGradient(
                this.x,
                this.y,
                0,
                this.x,
                this.y,
                this.size * 2.6
            );

            gradient.addColorStop(
                0,
                `rgba(${r}, ${g}, ${b}, ${opacity})`
            );

            gradient.addColorStop(
                0.38,
                `rgba(${r}, ${g}, ${b}, ${opacity * 0.55})`
            );

            gradient.addColorStop(
                1,
                `rgba(${r}, ${g}, ${b}, 0)`
            );

            context.beginPath();
            context.arc(
                this.x,
                this.y,
                this.size * 2.6,
                0,
                Math.PI * 2
            );

            context.fillStyle = gradient;
            context.fill();
        }

        get isAlive() {
            return this.life > 0;
        }
    }

    function createTrailParticles(speed) {
        const movementStrength = Math.min(2.4, 0.7 + speed / 35);
        const particleCount = speed > 25 ? 3 : 2;

        for (let index = 0; index < particleCount; index += 1) {
            particles.push(
                new Particle(
                    mouse.x,
                    mouse.y,
                    movementStrength
                )
            );
        }

        auroraPoints.push(
            new AuroraPoint(mouse.x, mouse.y, speed)
        );

        if (particles.length > SETTINGS.maximumParticles) {
            particles.splice(
                0,
                particles.length - SETTINGS.maximumParticles
            );
        }

        if (auroraPoints.length > 28) {
            auroraPoints.splice(
                0,
                auroraPoints.length - 28
            );
        }
    }

    function drawAuroraRibbon() {
        if (auroraPoints.length < 2) {
            return;
        }

        context.save();
        context.lineCap = "round";
        context.lineJoin = "round";

        for (
            let index = 1;
            index < auroraPoints.length;
            index += 1
        ) {
            const previousPoint = auroraPoints[index - 1];
            const currentPoint = auroraPoints[index];

            const opacity =
                Math.min(
                    previousPoint.life / previousPoint.maximumLife,
                    currentPoint.life / currentPoint.maximumLife
                ) * 0.19;

            const gradient = context.createLinearGradient(
                previousPoint.x,
                previousPoint.y,
                currentPoint.x,
                currentPoint.y
            );

            gradient.addColorStop(
                0,
                `rgba(
                    ${previousPoint.colour.r},
                    ${previousPoint.colour.g},
                    ${previousPoint.colour.b},
                    ${opacity}
                )`
            );

            gradient.addColorStop(
                1,
                `rgba(
                    ${currentPoint.colour.r},
                    ${currentPoint.colour.g},
                    ${currentPoint.colour.b},
                    ${opacity}
                )`
            );

            context.beginPath();
            context.moveTo(previousPoint.x, previousPoint.y);

            const middleX =
                (previousPoint.x + currentPoint.x) / 2;

            const middleY =
                (previousPoint.y + currentPoint.y) / 2;

            context.quadraticCurveTo(
                previousPoint.x,
                previousPoint.y,
                middleX,
                middleY
            );

            context.lineWidth =
                Math.max(5, currentPoint.size * 0.75);

            context.strokeStyle = gradient;
            context.shadowBlur = 25;
            context.shadowColor = gradient;
            context.stroke();
        }

        context.restore();
    }

    function drawNeuralConnections() {
        context.save();

        for (
            let firstIndex = 0;
            firstIndex < particles.length;
            firstIndex += 1
        ) {
            const firstParticle = particles[firstIndex];

            for (
                let secondIndex = firstIndex + 1;
                secondIndex < particles.length;
                secondIndex += 1
            ) {
                const secondParticle = particles[secondIndex];

                const distance = distanceBetween(
                    firstParticle.x,
                    firstParticle.y,
                    secondParticle.x,
                    secondParticle.y
                );

                if (distance > SETTINGS.connectionDistance) {
                    continue;
                }

                const distanceOpacity =
                    1 - distance / SETTINGS.connectionDistance;

                const lifeOpacity = Math.min(
                    firstParticle.life /
                        firstParticle.maximumLife,
                    secondParticle.life /
                        secondParticle.maximumLife
                );

                const opacity =
                    distanceOpacity * lifeOpacity * 0.22;

                const gradient = context.createLinearGradient(
                    firstParticle.x,
                    firstParticle.y,
                    secondParticle.x,
                    secondParticle.y
                );

                gradient.addColorStop(
                    0,
                    `rgba(
                        ${firstParticle.colour.r},
                        ${firstParticle.colour.g},
                        ${firstParticle.colour.b},
                        ${opacity}
                    )`
                );

                gradient.addColorStop(
                    1,
                    `rgba(
                        ${secondParticle.colour.r},
                        ${secondParticle.colour.g},
                        ${secondParticle.colour.b},
                        ${opacity}
                    )`
                );

                context.beginPath();
                context.moveTo(
                    firstParticle.x,
                    firstParticle.y
                );

                context.lineTo(
                    secondParticle.x,
                    secondParticle.y
                );

                context.lineWidth = 0.8;
                context.strokeStyle = gradient;
                context.stroke();
            }

            if (!mouse.visible) {
                continue;
            }

            const mouseDistance = distanceBetween(
                firstParticle.x,
                firstParticle.y,
                mouse.x,
                mouse.y
            );

            if (
                mouseDistance <=
                SETTINGS.mouseConnectionDistance
            ) {
                const opacity =
                    (
                        1 -
                        mouseDistance /
                            SETTINGS.mouseConnectionDistance
                    ) *
                    (
                        firstParticle.life /
                        firstParticle.maximumLife
                    ) *
                    0.28;

                context.beginPath();
                context.moveTo(
                    firstParticle.x,
                    firstParticle.y
                );

                context.lineTo(mouse.x, mouse.y);

                context.lineWidth = 0.7;
                context.strokeStyle =
                    `rgba(99, 102, 241, ${opacity})`;

                context.stroke();
            }
        }

        context.restore();
    }

    function drawCursorGlow() {
        if (!mouse.visible) {
            return;
        }

        const gradient = context.createRadialGradient(
            mouse.x,
            mouse.y,
            0,
            mouse.x,
            mouse.y,
            48
        );

        gradient.addColorStop(
            0,
            "rgba(255, 255, 255, 0.45)"
        );

        gradient.addColorStop(
            0.18,
            "rgba(96, 165, 250, 0.25)"
        );

        gradient.addColorStop(
            0.5,
            "rgba(139, 92, 246, 0.12)"
        );

        gradient.addColorStop(
            1,
            "rgba(139, 92, 246, 0)"
        );

        context.beginPath();
        context.arc(mouse.x, mouse.y, 48, 0, Math.PI * 2);
        context.fillStyle = gradient;
        context.fill();

        context.beginPath();
        context.arc(mouse.x, mouse.y, 7, 0, Math.PI * 2);
        context.strokeStyle = "rgba(96, 165, 250, 0.75)";
        context.lineWidth = 1.4;
        context.stroke();
    }

    function updateObjects() {
        for (const particle of particles) {
            particle.update();
        }

        for (const auroraPoint of auroraPoints) {
            auroraPoint.update();
        }

        particles = particles.filter(
            particle => particle.isAlive
        );

        auroraPoints = auroraPoints.filter(
            point => point.isAlive
        );
    }

    function animate() {
        context.clearRect(0, 0, width, height);

        drawAuroraRibbon();

        for (const auroraPoint of auroraPoints) {
            auroraPoint.draw();
        }

        drawNeuralConnections();

        for (const particle of particles) {
            particle.draw();
        }

        drawCursorGlow();
        updateObjects();

        animationFrameId =
            window.requestAnimationFrame(animate);
    }

    function handleMouseMove(event) {
        mouse.previousX = mouse.x;
        mouse.previousY = mouse.y;

        mouse.x = event.clientX;
        mouse.y = event.clientY;
        mouse.visible = true;
        mouse.moving = true;

        const movementDistance = distanceBetween(
            mouse.x,
            mouse.y,
            mouse.previousX,
            mouse.previousY
        );

        const spawnDistance = distanceBetween(
            mouse.x,
            mouse.y,
            lastSpawnX,
            lastSpawnY
        );

        if (spawnDistance >= SETTINGS.spawnDistance) {
            createTrailParticles(movementDistance);

            lastSpawnX = mouse.x;
            lastSpawnY = mouse.y;
        }

        window.clearTimeout(movementTimer);

        movementTimer = window.setTimeout(() => {
            mouse.moving = false;
        }, 90);
    }

    function handleMouseLeave() {
        mouse.visible = false;
        mouse.moving = false;
    }

    function handleMouseEnter(event) {
        mouse.x = event.clientX;
        mouse.y = event.clientY;
        mouse.visible = true;
    }

    function destroy() {
        if (animationFrameId) {
            window.cancelAnimationFrame(animationFrameId);
        }

        window.removeEventListener("resize", resizeCanvas);
        window.removeEventListener("mousemove", handleMouseMove);
        document.removeEventListener(
            "mouseleave",
            handleMouseLeave
        );

        document.removeEventListener(
            "mouseenter",
            handleMouseEnter
        );
    }

    resizeCanvas();

    window.addEventListener("resize", resizeCanvas);
    window.addEventListener("mousemove", handleMouseMove);

    document.addEventListener(
        "mouseleave",
        handleMouseLeave
    );

    document.addEventListener(
        "mouseenter",
        handleMouseEnter
    );

    window.addEventListener("beforeunload", destroy);

    animate();
})();