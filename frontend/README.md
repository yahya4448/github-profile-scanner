# Frontend - GitHub Profile Scanner

Interface moderne et réactive pour scanner les profils GitHub.

## 🎯 Fonctionnalités

- ✅ Interface utilisateur intuitive et responsive
- 📱 Adaptée pour mobile et desktop
- 🎨 Design moderne avec gradients
- ⚡ Temps réel avec animations
- 📊 Affichage détaillé des statistiques GitHub

## 📋 Prérequis

- Docker et Docker Compose
- OU Node.js 18+ pour le développement local

## 🚀 Lancement avec Docker

```bash
# Depuis le répertoire racine du projet
docker-compose up --build

# Le frontend sera accessible sur: http://localhost:8080
```

## 🛠️ Développement Local

```bash
# Sans Docker
npx http-server -p 8080 -c-1

# Ou avec Python 3
python -m http.server 8080

# Accédez à: http://localhost:8080
```

## 📝 Utilisation

1. Entrez un username GitHub dans le champ de recherche
2. Cliquez sur "Analyser" ou appuyez sur Entrée
3. Les statistiques GitHub s'affichent:
   - Nombre total de repositories
   - Langage de programmation principal
   - Distribution des langages utilisés

## 🔧 Configuration

L'URL de l'API est configurée dans `script.js`:

```javascript
const API_BASE_URL = 'http://api_a:5000'; // Docker
// const API_BASE_URL = 'http://localhost:5001'; // Local dev
```

Décommentez la ligne appropriée selon votre environnement.

## 📂 Structure

```
frontend/
├── index.html      # Structure HTML
├── style.css       # Styles et responsive design
├── script.js       # Logique JavaScript
├── Dockerfile      # Configuration Docker
└── .dockerignore   # Fichiers ignorés pour Docker
```

## 🌐 CORS

Le frontend communique avec l'API A via HTTP/REST avec CORS activé pour un accès cross-origin sécurisé.
