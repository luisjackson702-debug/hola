from flask import Flask
import threading
import webbrowser

app = Flask(__name__)

HTML = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Entre Secretos y Líneas</title>
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>💌</text></svg>" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&display=swap" rel="stylesheet" />
  <style>
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: 'DM Sans', sans-serif;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      background: linear-gradient(160deg, #fce4ec 0%, #f3e5f5 50%, #ede7f6 100%);
      padding: 2rem 1rem;
    }

    .card {
      background: rgba(255,255,255,0.75);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border: 1px solid rgba(255,255,255,0.6);
      border-radius: 24px;
      padding: 2.5rem 2rem 3rem;
      max-width: 420px;
      width: 100%;
      display: flex;
      flex-direction: column;
      align-items: center;
      box-shadow: 0 8px 32px rgba(200,100,180,0.12);
    }

    .avatar {
      width: 96px;
      height: 96px;
      border-radius: 50%;
      background: linear-gradient(135deg, #f48fb1, #ce93d8);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 2.4rem;
      margin-bottom: 1rem;
      border: 3px solid rgba(244,143,177,0.5);
    }

    .name {
      font-size: 1.1rem;
      font-weight: 600;
      color: #3a1a2e;
      margin-bottom: 0.5rem;
    }

    .bio {
      font-size: 0.82rem;
      color: #7a5a6e;
      text-align: center;
      line-height: 1.55;
      margin-bottom: 2rem;
      max-width: 360px;
    }

    .btn {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      width: 100%;
      padding: 0.85rem 1.5rem;
      border-radius: 999px;
      border: 1px solid rgba(200,100,160,0.25);
      background: white;
      color: #3a1a2e;
      font-family: 'DM Sans', sans-serif;
      font-size: 0.92rem;
      font-weight: 500;
      cursor: pointer;
      text-decoration: none;
      transition: background 0.15s, transform 0.1s, box-shadow 0.15s;
      margin-bottom: 0.75rem;
      box-shadow: 0 2px 8px rgba(200,100,160,0.08);
    }

    .btn:hover {
      background: #fce4ec;
      transform: scale(1.02);
      box-shadow: 0 4px 16px rgba(200,100,160,0.18);
    }

    .btn:active { transform: scale(0.98); }

    .ig-icon { width: 22px; height: 22px; flex-shrink: 0; }

    .footer {
      margin-top: 2.5rem;
      font-size: 0.72rem;
      color: #b08aa0;
      text-align: center;
    }
  </style>
</head>
<body>
  <div class="card">
    <div class="avatar">💌</div>
    <p class="name">Entre Secretos y Líneas</p>
    <p class="bio">
      Palabras que nunca enviamos, emociones que sí sentimos…<br><br>
      Un espacio seguro donde puedes ser tú sin miedo 💭<br><br>
      Escribe lo que te pasó hoy, lo que te dolió, lo que te hizo feliz o lo que no puedes decir en voz alta 🫶<br><br>
      Aquí nadie juzga, todos sentimos ✨<br><br>
      Tus pensamientos importan, tu historia también<br><br>
      🌙 Días buenos, días malos… todos caben aquí<br>
      💬 Desahógate, conecta y no te guardes nada<br>
      👇 Únete y deja salir lo que llevas dentro
    </p>

    <a class="btn" href="https://www.instagram.com/cartas.sin.sobres?igsh=MTRkYjJpMjExaDlxOA==" target="_blank" rel="noopener noreferrer">
      <svg class="ig-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <radialGradient id="igGrad" cx="30%" cy="107%" r="150%">
            <stop offset="0%" stop-color="#fdf497"/>
            <stop offset="5%" stop-color="#fdf497"/>
            <stop offset="45%" stop-color="#fd5949"/>
            <stop offset="60%" stop-color="#d6249f"/>
            <stop offset="90%" stop-color="#285AEB"/>
          </radialGradient>
        </defs>
        <rect x="2" y="2" width="20" height="20" rx="5.5" fill="url(#igGrad)"/>
        <circle cx="12" cy="12" r="4.5" stroke="white" stroke-width="1.5" fill="none"/>
        <circle cx="17.2" cy="6.8" r="1" fill="white"/>
      </svg>
      Instagram — Entre Secretos y Líneas
    </a>

    <p class="footer">fab.cv432 · cartas_sin_sobre</p>
  </div>
</body>
</html>"""


@app.route("/")
def index():
    return HTML


def abrir_navegador():
    webbrowser.open("http://localhost:5000")


if __name__ == "__main__":
    print("=" * 40)
    print("  Abriendo en: http://localhost:5000")
    print("  Presiona Ctrl+C para detener")
    print("=" * 40)
    threading.Timer(1.0, abrir_navegador).start()
    app.run(port=5000)
