from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from pydantic import BaseModel

app = Flask(__name__)
CORS(app)

class UserRequest(BaseModel):
    username: str

@app.route('/')
def hello():
    return {"message": "API A - GitHub Profile Scanner Entry Point"}

@app.route('/inspect/<username>', methods=['GET'])
def inspect_user(username):
    """
    API A (L'Entrée) : Reçoit un nom d'utilisateur GitHub et appelle l'API B
    """
    if not username:
        return jsonify({"error": "Username is required"}), 400
    
    try:
        # Appel à l'API B
        response = requests.post(
            'http://api_b:5000/analyze',
            json={"username": username},
            timeout=10
        )
        return response.json(), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Failed to communicate with API B: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
