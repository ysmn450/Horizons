from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app, origins="*")

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/style.css')
def style():
    return send_from_directory('.', 'style.css')

@app.route('/images/<filename>')
def images(filename):
    return send_from_directory('images', filename)

@app.route('/chat', methods=['POST', 'OPTIONS'])
def chat():
    if request.method == 'OPTIONS':
        return '', 200
    data = request.get_json()
    question = data['message']
    
    reponse = requests.post('http://localhost:11434/api/generate', json={
        "model": "llama3.2:1b",
        "prompt": f"Tu es un assistant de voyage pour le site Horizons. Réponds uniquement aux questions sur les voyages, destinations et tourisme. Question : {question}",
        "stream": False
    })
    
    resultat = reponse.json()
    texte = resultat.get('response') or str(resultat)
    return jsonify({"reponse": texte})

if __name__ == '__main__':
    app.run(port=5000, debug=True)