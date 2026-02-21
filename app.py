from flask import Flask, render_template
import requests

app = Flask(__name__)

# --- MEMBRES DISCORD ---
def get_discord_members():
    url = "https://discord.com/api/guilds/ID_SERVEUR/widget.json"
    
    try:
        data = requests.get(url).json()
        return data["presence_count"]
    except:
        return "Indisponible"

# --- PAGE ACCUEIL ---
@app.route('/')
def accueil():
    membres = get_discord_members()
    return render_template("index.html", membres=membres)

# --- PAGE BIENVENUE ---
@app.route('/bienvenue')
def bienvenue():
    return render_template("bienvenue.html")

# --- PAGE METIERS ---
@app.route('/taff')
def taff():
    return render_template("taff.html")

# --- PAGE DISCORD ---
@app.route('/discord')
def discord():
    membres = get_discord_members()
    return render_template("discord.html", membres=membres)

# --- LANCEMENT ---
if __name__ == '__main__':
    app.run(debug=True)