# 🔍 GitHub Profile Scanner

<img src="https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python" alt="Python">
<img src="https://img.shields.io/badge/Flask-Latest-green?style=for-the-badge&logo=flask" alt="Flask">
<img src="https://img.shields.io/badge/Docker-Supported-2496ED?style=for-the-badge&logo=docker" alt="Docker">
<img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="License">

> 🚀 Analysez les profils GitHub en temps réel avec une architecture microservices élégante et scalable

---

## ✨ Fonctionnalités

✅ **Interface Web Moderne**
- Design responsive et attractif
- Animations fluides
- Mode dégradé (gradient violet/bleu)
- Compatible mobile, tablet, desktop

✅ **Architecture Microservices**
- 3 APIs en pipeline coordonné
- Communication HTTP/REST
- Déploiement Docker containerisé
- Scalable et maintenable

✅ **Analyse Complète**
- Nombre de repositories
- Langage principal identifié
- Distribution complète des langages
- Résumé formaté ASCII art

✅ **Prêt pour Production**
- CORS configuré
- Gestion d'erreurs robuste
- Timeouts définis
- Logs détaillés

---

## 🏗️ Architecture

```
┌─────────────────────────────────────┐
│       Frontend (React/HTML/CSS)     │
│     Interface Utilisateur Moderne    │
└──────────────┬──────────────────────┘
               │ HTTP GET + CORS
               ▼
┌──────────────────────────────────────┐
│    API A - Point d'Entrée            │
│    • Reçoit la requête du frontend   │
│    • Valide le username GitHub       │
│    • Orchestre l'appel à API B       │
└──────────────┬───────────────────────┘
               │ HTTP POST
               ▼
┌──────────────────────────────────────┐
│    API B - Analyseur                 │
│    • Récupère les repos GitHub       │
│    • Calcule les statistiques        │
│    • Appelle API C pour formatter    │
└──────────────┬───────────────────────┘
               │ HTTP POST
               ▼
┌──────────────────────────────────────┐
│    API C - Formatteur                │
│    • Formate les données             │
│    • Génère le résumé lisible        │
│    • Retourne le JSON final          │
└──────────────────────────────────────┘
```

---

## 🚀 Démarrage Rapide

### 📋 Prérequis
- Docker & Docker Compose (recommandé)
- OU Python 3.9+ + Node.js 18+

### 🐳 Avec Docker (2 commandes)

```bash
# Cloner le projet
git clone https://github.com/VOTRE_USERNAME/github-profile-scanner.git
cd github-profile-scanner

# Lancer tout
docker-compose up --build

# Accéder à http://localhost:8080
```

### 🖥️ Développement Local

#### 1. Configuration Python
```bash
# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate      # macOS/Linux

# Installer les dépendances
pip install -r api_a/requirements.txt
```

#### 2. Lancer les 3 APIs

**Terminal 1 - API C (port 5003)**
```bash
cd api_c && python main.py
```

**Terminal 2 - API B (port 5002)**
```bash
cd api_b && python main.py
```

**Terminal 3 - API A (port 5001)**
```bash
cd api_a && python main.py
```

#### 3. Lancer le Frontend

**Terminal 4 (port 8080)**
```bash
# Modifier frontend/script.js:
const API_BASE_URL = 'http://localhost:5001';

# Puis:
python -m http.server 8080 --directory frontend
```

Accédez à `http://localhost:8080`

---

## 📚 Documentation Complète

| Document | Description |
|----------|------------|
| **[ARCHITECTURE.md](./ARCHITECTURE.md)** | Vue d'ensemble technique complète |
| **[DEPLOIEMENT.md](./DEPLOIEMENT.md)** | Guide de déploiement détaillé (Vercel, Railway, Heroku) |
| **[DEPLOIEMENT_RAPIDE.md](./DEPLOIEMENT_RAPIDE.md)** | Déployer en 10 minutes ⚡ |
| **[LANCEMENT.md](./LANCEMENT.md)** | Guide local et troubleshooting |
| **[RESUME_MODIFICATIONS.md](./RESUME_MODIFICATIONS.md)** | Tous les changements apportés |

---

## 🌐 Déploiement sur Internet

### ⚡ Railway (Recommandé - Tout-en-un)

```bash
# 1. Installer Railway CLI
npm install -g @railway/cli

# 2. Se connecter
railway login

# 3. Déployer (Railway détecte docker-compose.yml)
railway init
railway up
```

✅ Instant deployment! Railway gère tout:
- Construction des images Docker
- Exposition des URLs publiques
- Auto-scaling
- Monitoring

### 📦 Vercel + Railway

**Frontend sur Vercel** (plus rapide):
```bash
vercel --prod
```

**APIs sur Railway**:
```bash
railway up
```

👉 Guide complet: Voir [DEPLOIEMENT_RAPIDE.md](./DEPLOIEMENT_RAPIDE.md)

---

## 🔄 Flux de Requête

### Exemple: Analyser l'utilisateur `linus`

```
1. Navigateur → Frontend (http://localhost:8080)
   L'utilisateur entre "linus" et clique "Analyser"
   
2. Frontend → API A (GET /inspect/linus)
   {
     "username": "linus",
     "summary": "📊 GitHub Profile Summary..."
     "statistics": { ... }
   }
   
3. API A → API B (POST /analyze)
   • Appelle GitHub API
   • Récupère les repos de linus
   • Calcule statistiques
   
4. API B → API C (POST /format)
   • Formate les données
   • Génère le résumé
   
5. Chaîne retour vers Frontend
   • Affiche le résumé
   • Affiche les statistiques
```

---

## 📊 Technologie Stack

### Frontend
- **HTML5** - Structure
- **CSS3** - Design moderne + Animations
- **JavaScript Vanilla** - Logique sans dépendances
- **http-server** - Serveur statique

### Backend
- **Python 3.9** - Langage
- **Flask** - Framework web
- **Flask-CORS** - CORS pour communication cross-origin
- **Requests** - Appels HTTP
- **Pydantic** - Validation de données

### Infrastructure
- **Docker** - Containerisation
- **Docker Compose** - Orchestration
- **Railway / Vercel** - Cloud deployment

---

## 🔐 Variables d'Environnement

Créez un fichier `.env` (ignoré par git):

```env
# Production
FLASK_ENV=production
DEBUG=false

# GitHub API (optionnel pour plus de requêtes)
GITHUB_TOKEN=votre_token_github
```

---

## 📈 Performance & Limites

| Aspect | Détail |
|--------|--------|
| **Rate Limiting** | 60 requêtes/heure (GitHub API public) |
| **Timeout** | 10 secondes par appel HTTP |
| **Réponse moyenne** | ~500ms pour analyse complète |
| **Concurrent users** | Scalable (Railway gère auto) |

**💡 Conseil:** Ajoutez un GitHub Token pour 5000 req/heure (voir `.env`)

---

## 🧪 Tests

### Tester l'API directement

```bash
# API C (Formatter)
curl -X POST http://localhost:5003/format \
  -H "Content-Type: application/json" \
  -d '{"username": "torvalds", "total_repos": 5, "main_language": "C", "languages": {"C": 4}}'

# API B (Analyseur)
curl -X POST http://localhost:5002/analyze \
  -H "Content-Type: application/json" \
  -d '{"username": "torvalds"}'

# API A (Point d'entrée)
curl http://localhost:5001/inspect/torvalds
```

---

## 🐛 Troubleshooting

### ❌ "Failed to fetch" au démarrage
**Cause:** APIs pas encore prêtes  
**Solution:** Attendez que `docker-compose logs` affiche "Running"

### ❌ "Cannot reach api_a" en Docker
**Cause:** URL incorrecte  
**Solution:** Utilisez `http://localhost:5001` (pas `http://api_a:5000`)

### ❌ CORS error
**Cause:** API n'a pas CORS activé  
**Solution:** Vérifiez `from flask_cors import CORS; CORS(app)` dans API A

Voir [LANCEMENT.md](./LANCEMENT.md) pour plus

---

## 📝 Exemples d'Utilisation

### Rechercher un utilisateur GitHub

1. Ouvrez http://localhost:8080
2. Entrez un username (ex: `torvalds`, `gvanrossum`, `dhh`)
3. Cliquez "Analyser"
4. Voyez les statistiques instantanément ✨

### Interface en Action

```
🔍 GitHub Profile Scanner
Découvrez les statistiques GitHub d'un utilisateur

┌────────────────────────────────────────┐
│ yahya448                   [Analyser]  │ ← Entrez le username
└────────────────────────────────────────┘

📊 Statistiques
├─ Nombre de repositories: 45
├─ Langage principal: Python
└─ Distribution: Python(25) JavaScript(15) TypeScript(5)
```

---

## 🤝 Contribution

Les contributions sont bienvenues! 

```bash
# Fork le projet
# Créez une branche (git checkout -b feature/amazing-feature)
# Committez (git commit -m 'Add amazing feature')
# Poussez (git push origin feature/amazing-feature)
# Ouvrez une Pull Request
```

---

## 📄 License

Ce projet est sous license MIT - voir [LICENSE](./LICENSE) file pour détails

---

## 👤 À Propos

Créé par des passionnés de code et d'architecture logicielle.

🌟 Si vous aimez ce projet, n'hésitez pas à laisser une étoile!

---

## 📞 Support & Questions

- 📖 Consultez la [Documentation Complète](./ARCHITECTURE.md)
- 🚀 Guide rapide: [DEPLOIEMENT_RAPIDE.md](./DEPLOIEMENT_RAPIDE.md)
- 🐛 Problèmes? Voir [LANCEMENT.md](./LANCEMENT.md)
- 💬 Questions? Ouvrez une Issue

---

<div align="center">

**Fait avec ❤️ en utilisant Flask, Docker, et un peu de magie ✨**

[⬆ Retour en haut](#-github-profile-scanner)

</div>
