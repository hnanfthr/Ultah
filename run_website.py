import os
import webbrowser

HTML_CONTENT = """<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Happy Birthday! 🎂</title>
    <link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary: #ff758c;
            --secondary: #ff7eb3;
            --bg: #ffe4e1;
            --text: #4a4a4a;
        }

        body {
            margin: 0;
            padding: 0;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            background: linear-gradient(135deg, var(--bg) 0%, #fff0f5 100%);
            font-family: 'Poppins', sans-serif;
            overflow: hidden;
            color: var(--text);
        }

        .container {
            text-align: center;
            z-index: 10;
            padding: 40px;
            background: rgba(255, 255, 255, 0.5);
            backdrop-filter: blur(10px);
            border-radius: 30px;
            box-shadow: 0 8px 32px 0 rgba(255, 118, 143, 0.2);
            border: 1px solid rgba(255, 255, 255, 0.6);
            max-width: 90%;
            width: 450px;
            transform: translateY(20px);
            opacity: 0;
            animation: floatUp 1.5s ease-out forwards;
        }

        @keyframes floatUp {
            to {
                transform: translateY(0);
                opacity: 1;
            }
        }

        h1 {
            font-family: 'Dancing Script', cursive;
            font-size: 3.5rem;
            margin: 0;
            background: linear-gradient(to right, var(--primary), var(--secondary));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.05);
        }

        .cake-container {
            font-size: 6rem;
            margin: 10px 0;
            animation: bounce 2s infinite;
        }

        @keyframes bounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-10px); }
        }

        p.message {
            font-size: 1.1rem;
            line-height: 1.6;
            margin: 20px 0;
            color: #555;
        }

        .btn {
            background: linear-gradient(45deg, var(--primary), var(--secondary));
            color: white;
            border: none;
            padding: 12px 30px;
            font-size: 1.1rem;
            font-family: 'Poppins', sans-serif;
            font-weight: 600;
            border-radius: 50px;
            cursor: pointer;
            transition: transform 0.3s, box-shadow 0.3s;
            box-shadow: 0 4px 15px rgba(255, 118, 143, 0.4);
            margin-top: 10px;
        }

        .btn:hover {
            transform: translateY(-3px) scale(1.05);
            box-shadow: 0 6px 20px rgba(255, 118, 143, 0.6);
        }

        .hidden-message {
            display: none;
            margin-top: 25px;
            padding-top: 20px;
            border-top: 2px dashed rgba(255, 118, 143, 0.3);
            animation: fadeIn 1s ease-in;
        }

        .hidden-message p {
            margin: 10px 0;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: scale(0.95); }
            to { opacity: 1; transform: scale(1); }
        }

        /* Confetti */
        .confetti {
            position: absolute;
            width: 10px;
            height: 10px;
            z-index: 100;
        }
    </style>
</head>
<body>

    <div class="container">
        <h1>Happy Birthday!</h1>
        <div class="cake-container">🎂</div>
        <p class="message">
            Selamat ulang tahun! 🎉<br>
            Semoga hari ini seindah senyummu, dan tahun ini membawa banyak kebahagiaan, rezeki, dan cinta buat kamu.
        </p>
        <button class="btn" onclick="openGift()">Buka Kado 🎁</button>
        
        <div class="hidden-message" id="secret">
            <p><strong>Surprise! 🎊</strong></p>
            <p>Terima kasih sudah lahir ke dunia dan jadi orang yang hebat. Teruslah bersinar dan jangan lupa bahagia hari ini! ✨💖</p>
        </div>
    </div>

    <script>
        function openGift() {
            document.getElementById('secret').style.display = 'block';
            document.querySelector('.btn').style.display = 'none';
            fireConfetti();
            
            // Fire multiple times for effect
            setTimeout(fireConfetti, 500);
            setTimeout(fireConfetti, 1000);
        }

        function fireConfetti() {
            const colors = ['#ff758c', '#ff7eb3', '#ffd700', '#87ceeb', '#98fb98', '#ffb6c1'];
            for (let i = 0; i < 80; i++) {
                createConfetti(colors[Math.floor(Math.random() * colors.length)]);
            }
        }

        function createConfetti(color) {
            const confetti = document.createElement('div');
            confetti.classList.add('confetti');
            confetti.style.backgroundColor = color;
            confetti.style.left = Math.random() * 100 + 'vw';
            confetti.style.top = -10 + 'px';
            confetti.style.borderRadius = (Math.random() > 0.5 ? '50%' : '0');
            confetti.style.transform = `rotate(${Math.random() * 360}deg)`;
            
            document.body.appendChild(confetti);

            const animationDuration = Math.random() * 3 + 2;
            const dropAmount = Math.random() * 50 + 50; 
            
            confetti.animate([
                { transform: `translate3d(0,0,0) rotate(0deg)`, opacity: 1 },
                { transform: `translate3d(${Math.random()*200 - 100}px, ${dropAmount}vh, 0) rotate(${Math.random()*720}deg)`, opacity: 0 }
            ], {
                duration: animationDuration * 1000,
                easing: 'cubic-bezier(.37,0,.63,1)',
                fill: 'forwards'
            });

            setTimeout(() => {
                confetti.remove();
            }, animationDuration * 1000);
        }

        // Auto floating hearts in background
        setInterval(() => {
            const heart = document.createElement('div');
            const hearts = ['💖', '🌸', '✨', '🌷'];
            heart.innerHTML = hearts[Math.floor(Math.random() * hearts.length)];
            heart.style.position = 'absolute';
            heart.style.left = Math.random() * 100 + 'vw';
            heart.style.bottom = '-20px';
            heart.style.fontSize = (Math.random() * 15 + 10) + 'px';
            heart.style.opacity = Math.random() * 0.4 + 0.2;
            heart.style.zIndex = 1;
            document.body.appendChild(heart);

            const duration = Math.random() * 5 + 8;
            heart.animate([
                { transform: `translateY(0) rotate(0deg)` },
                { transform: `translateY(-110vh) rotate(${Math.random()*360}deg)` }
            ], {
                duration: duration * 1000,
                easing: 'linear',
                fill: 'forwards'
            });

            setTimeout(() => {
                heart.remove();
            }, duration * 1000);
        }, 400);
    </script>
</body>
</html>"""

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    html_path = os.path.join(script_dir, "index.html")
    
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)
        
    print(f"Website ultah berhasil dibuat di: {html_path}")
    print("Membuka di browser...")
    
    webbrowser.open(f"file://{html_path}")

if __name__ == "__main__":
    main()
