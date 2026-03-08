from flask import Flask, request, jsonify
import requests
from pydantic import BaseModel
from collections import Counter

app = Flask(__name__)

class RepoStats(BaseModel):
    username: str
    total_repos: int
    main_language: str
    languages: dict

@app.route('/')
def hello():
    return {"message": "API B - GitHub Profile Analyzer"}

@app.route('/analyze', methods=['POST'])
def analyze_user():
    """
    API B (L'Analyseur) : Reçoit les données de l'API A, appelle l'API GitHub
    pour récupérer les dépôts, calcule les statistiques et envoie à l'API C
    """
    data = request.get_json()
    username = data.get('username')
    
    if not username:
        return jsonify({"error": "Username is required"}), 400
    
    try:
        # Appel à l'API GitHub
        gh_response = requests.get(
            f'https://api.github.com/users/{username}/repos',
            timeout=10
        )
        
        if gh_response.status_code != 200:
            return jsonify({"error": "User not found on GitHub"}), 404
        
        repos = gh_response.json()
        
        # Calcul des statistiques
        total_repos = len(repos)
        languages = []
        
        for repo in repos:
            if repo.get('language'):
                languages.append(repo['language'])
        
        # Langage le plus utilisé
        main_language = Counter(languages).most_common(1)[0][0] if languages else "Unknown"
        language_stats = dict(Counter(languages))
        
        # Préparation des données pour l'API C
        stats = {
            "username": username,
            "total_repos": total_repos,
            "main_language": main_language,
            "languages": language_stats
        }
        
        # Appel à l'API C pour formater les données
        format_response = requests.post(
            'http://api_c:5000/format',
            json=stats,
            timeout=10
        )
        
        return format_response.json(), format_response.status_code
        
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Error: {str(e)}"}), 500
    except Exception as e:
        return jsonify({"error": f"Internal error: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
