from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CC1 DevOps - Keyce</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%); color: #ffffff; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .card { background: rgba(255, 255, 255, 0.06); backdrop-filter: blur(12px); border: 1px solid rgba(255, 255, 255, 0.15); border-radius: 16px; padding: 40px; max-width: 500px; text-align: center; box-shadow: 0 12px 40px rgba(0, 0, 0, 0.5); }
        h1 { color: #00e5ff; font-size: 2.2rem; margin-bottom: 20px; text-transform: uppercase; letter-spacing: 1px; }
        p { font-size: 1.2rem; line-height: 1.6; color: #e0e0e0; }
        .highlight { color: #ff4081; font-weight: bold; }
        .badge { display: inline-block; margin-top: 25px; padding: 8px 24px; background-color: rgba(0, 229, 255, 0.12); border: 1px solid #00e5ff; border-radius: 30px; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 2px; }
    </style>
</head>
<body>
    <div class="card">
        <h1>Épreuve de CC1</h1>
        <p>Bonjour à tous, Ceci est une simple application conteneurisée avec Docker par <span class="highlight">Messina Ocanne</span> !</p>
        <div class="badge">Conteneur Actif</div>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
