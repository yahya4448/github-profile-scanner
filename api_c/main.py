from flask import Flask, request, jsonify
from pydantic import BaseModel
from datetime import datetime

app = Flask(__name__)

class FormattedProfile(BaseModel):
    username: str
    summary: str
    statistics: dict

@app.route('/')
def hello():
    return {"message": "API C - GitHub Profile Formatter"}

@app.route('/format', methods=['POST'])
def format_profile():
    """
    API C (Le Formatteur) : Reçoit les statistiques, génère un résumé
    propre et le renvoie à la chaîne
    """
    data = request.get_json()
    username = data.get('username')
    total_repos = data.get('total_repos', 0)
    main_language = data.get('main_language', 'Unknown')
    languages = data.get('languages', {})
    
    try:
        # Génération du résumé formaté
        summary = f"""
📊 GitHub Profile Summary for {username}
{'='*50}

✅ Total Repositories: {total_repos}
🔧 Primary Language: {main_language}
📈 Language Distribution: {', '.join([f'{lang}({count})' for lang, count in languages.items()])}

Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        response = {
            "username": username,
            "summary": summary,
            "statistics": {
                "total_repos": total_repos,
                "main_language": main_language,
                "languages": languages
            },
            "status": "success"
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        return jsonify({"error": f"Formatting error: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
