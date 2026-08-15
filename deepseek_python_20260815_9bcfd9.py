import webview

html = r"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>You Made It</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            background: #0a0a0f;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            overflow: hidden;
            color: #ffffff;
            position: relative;
        }

        #particles {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: 0;
        }

        .background-grid {
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-image:
                linear-gradient(rgba(255, 255, 255, 0.03) 1px, transparent 1px),
                linear-gradient(90deg, rgba(255, 255, 255, 0.03) 1px, transparent 1px);
            background-size: 40px 40px;
            z-index: 0;
        }

        .card {
            position: relative;
            z-index: 10;
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 24px;
            padding: 60px 80px;
            text-align: center;
            box-shadow: 0 25px 50px rgba(0, 0, 0, 0.5), 0 0 0 1px rgba(255, 255, 255, 0.05) inset;
            transition: transform 0.2s ease-out;
            transform-style: preserve-3d;
            will-change: transform;
            animation: float 6s ease-in-out infinite;
        }

        .badge {
            display: inline-block;
            font-size: 0.75rem;
            letter-spacing: 0.3em;
            text-transform: uppercase;
            color: #a0aec0;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 50px;
            padding: 8px 18px;
            margin-bottom: 28px;
        }

        h1 {
            font-size: 4rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            background: linear-gradient(135deg, #a8edea 0%, #fed6e3 25%, #d299ff 50%, #a8edea 75%, #fed6e3 100%);
            background-size: 300% 300%;
            -webkit-background-clip: text;
            background-clip: text;
            -webkit-text-fill-color: transparent;
            color: transparent;
            animation: gradientShift 6s ease infinite;
            margin-bottom: 16px;
        }

        .subtitle {
            font-size: 1.1rem;
            color: #a0aec0;
            margin-bottom: 40px;
            font-weight: 400;
        }

        .button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border: none;
            color: #fff;
            padding: 14px 32px;
            font-size: 1rem;
            font-weight: 600;
            border-radius: 50px;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 10px 20px rgba(102, 126, 234, 0.3);
            letter-spacing: 0.02em;
            outline: none;
        }

        .button:hover {
            transform: translateY(-2px);
            box-shadow: 0 14px 25px rgba(102, 126, 234, 0.45);
        }

        .button:active {
            transform: translateY(0);
            box-shadow: 0 6px 15px rgba(102, 126, 234, 0.25);
        }

        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        @keyframes float {
            0% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
            100% { transform: translateY(0px); }
        }

        .card:hover {
            animation-play-state: paused;
        }
    </style>
</head>
<body>
    <div class="background-grid"></div>
    <canvas id="particles"></canvas>

    <div class="card" id="card">
        <div class="badge">2026</div>
        <h1>You made it.</h1>
        <p class="subtitle">Your modern application is running perfectly.</p>
        <button class="button" id="celebrateBtn">Celebrate</button>
    </div>

    <script>
        const canvas = document.getElementById('particles');
        const ctx = canvas.getContext('2d');
        let particles = [];

        function resizeCanvas() {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
        }

        window.addEventListener('resize', resizeCanvas);
        resizeCanvas();

        class Particle {
            constructor() {
                this.reset();
            }
            reset() {
                this.x = Math.random() * canvas.width;
                this.y = Math.random() * canvas.height;
                this.size = Math.random() * 2 + 1;
                this.speedX = (Math.random() - 0.5) * 0.4;
                this.speedY = (Math.random() - 0.5) * 0.4;
                this.opacity = Math.random() * 0.6 + 0.2;
            }
            update() {
                this.x += this.speedX;
                this.y += this.speedY;
                if (this.x < 0 || this.x > canvas.width || this.y < 0 || this.y > canvas.height) {
                    this.reset();
                }
            }
            draw() {
                ctx.beginPath();
                ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
                ctx.fillStyle = `rgba(255, 255, 255, ${this.opacity})`;
                ctx.fill();
            }
        }

        function createParticles() {
            particles = [];
            const count = Math.min(120, Math.floor(window.innerWidth / 12));
            for (let i = 0; i < count; i++) {
                particles.push(new Particle());
            }
        }

        createParticles();
        window.addEventListener('resize', () => {
            resizeCanvas();
            createParticles();
        });

        function animateParticles() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            particles.forEach(p => {
                p.update();
                p.draw();
            });
            requestAnimationFrame(animateParticles);
        }
        animateParticles();

        // Mouse parallax effect on card
        const card = document.getElementById('card');
        let isHovering = false;

        card.addEventListener('mouseenter', () => {
            isHovering = true;
            card.style.animationPlayState = 'paused';
        });

        card.addEventListener('mouseleave', () => {
            isHovering = false;
            card.style.transform = 'rotateX(0deg) rotateY(0deg)';
            card.style.animationPlayState = 'running';
        });

        document.addEventListener('mousemove', (e) => {
            if (!isHovering) return;
            const xAxis = (window.innerWidth / 2 - e.clientX) / 25;
            const yAxis = (window.innerHeight / 2 - e.clientY) / 25;
            card.style.transform = `rotateY(${xAxis}deg) rotateX(${yAxis}deg)`;
        });

        // Celebrate button interaction
        const btn = document.getElementById('celebrateBtn');
        btn.addEventListener('click', () => {
            btn.textContent = '🎉 You did it!';
            btn.style.background = 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)';
            setTimeout(() => {
                btn.textContent = 'Celebrate';
                btn.style.background = 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)';
            }, 1500);
        });
    </script>
</body>
</html>
"""

if __name__ == "__main__":
    webview.create_window(
        title="You Made It",
        html=html,
        width=1000,
        height=700,
        min_size=(600, 400),
        resizable=True,
        background_color='#0a0a0f'
    )
    webview.start()