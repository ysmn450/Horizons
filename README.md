# Horizons — Découvrez le Monde

Bienvenue sur Horizons, votre guide de voyage pour découvrir les plus belles destinations du monde.

## Technologies utilisées
- HTML / CSS
- Python / Flask (framework web pour connecter le site à l'IA)
- Ollama (IA locale) — modèle llama3.2:1b

## Prérequis
- Python installé
- Ollama installé : https://ollama.com

## Installation

### 1. Cloner le projet
git clone https://github.com/TON_USERNAME/horizons.git
cd horizons

### 2. Installer les dépendances Python
pip install flask flask-cors requests

### 3. Télécharger le modèle IA
ollama pull llama3.2:1b

### 4. Lancer le projet
py app.py

### 5. Ouvrir dans le navigateur
http://127.0.0.1:5000

## Fonctionnalités
- Plus de 60 destinations dans le monde
- Assistant IA de voyage (100% local, aucune API externe)
- Filtres par continent, budget, mois
- Interface responsive