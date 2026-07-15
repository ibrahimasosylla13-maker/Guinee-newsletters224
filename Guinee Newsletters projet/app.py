import sqlite3
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Autorise ton fichier HTML/JS local à communiquer avec Flask

DATABASE_FILE = 'database.db'

# ==============================================================================
# 1. INITIALISATION DE LA BASE DE DONNÉES
# ==============================================================================
def init_db():
    """Crée la base de données et la table des abonnés si elles n'existent pas encore."""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS subscribers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()
    print("[Python SQLite] Base de données initialisée avec succès !")

# On initialise la base de données dès le démarrage du script
init_db()


# ==============================================================================
# 2. ROUTE : AJOUTER UN ABONNÉ (POST)
# ==============================================================================
@app.route('/api/subscribe', methods=['POST'])
def subscribe():
    data = request.get_json()
    email = data.get('email')
    
    if not email:
        return jsonify({
            "status": "error", 
            "message": "Oups, l'adresse email est manquante !"
        }), 400
        
    try:
        # Connexion à la base de données
        conn = sqlite3.connect(DATABASE_FILE)
        cursor = conn.cursor()
        
        # Insertion de l'email
        cursor.execute('INSERT INTO subscribers (email) VALUES (?)', (email,))
        conn.commit()
        conn.close()
        
        print(f"[Python SQLite] Nouvel abonné enregistré : {email}")
        return jsonify({
            "status": "success", 
            "message": "Inscription enregistrée en base de données SQLite !"
        }), 200
        
    except sqlite3.IntegrityError:
        # Cette erreur se déclenche si l'email existe déjà (grâce à la contrainte UNIQUE)
        return jsonify({
            "status": "error", 
            "message": "Cet email est déjà inscrit à la newsletter !"
        }), 400
        
    except Exception as e:
        return jsonify({
            "status": "error", 
            "message": f"Erreur serveur : {str(e)}"
        }), 500


# ==============================================================================
# 3. ROUTE : RÉCUPÉRER TOUS LES ABONNÉS (GET)
# ==============================================================================
@app.route('/api/subscribers', methods=['GET'])
def get_subscribers():
    """Récupère la liste de tous les abonnés stockés en base de données."""
    try:
        conn = sqlite3.connect(DATABASE_FILE)
        cursor = conn.cursor()
        
        # On récupère les abonnés triés du plus récent au plus ancien
        cursor.execute('SELECT id, email, created_at FROM subscribers ORDER BY created_at DESC')
        rows = cursor.fetchall()
        conn.close()

        # On transforme les données SQL brutes en une liste de dictionnaires (JSON)
        subscribers_list = []
        for row in rows:
            subscribers_list.append({
                "id": row[0],
                "email": row[1],
                "created_at": row[2]
            })

        return jsonify({
            "status": "success", 
            "subscribers": subscribers_list
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error", 
            "message": f"Impossible de récupérer les données : {str(e)}"
        }), 500


# ==============================================================================
# 4. ROUTE : SUPPRIMER UN ABONNÉ (DELETE)
# ==============================================================================
@app.route('/api/subscribers/<int:sub_id>', methods=['DELETE'])
def delete_subscriber(sub_id):
    """Supprime un abonné de la base de données en fonction de son ID."""
    try:
        conn = sqlite3.connect(DATABASE_FILE)
        cursor = conn.cursor()
        
        # On exécute la requête SQL pour supprimer la ligne correspondante
        cursor.execute('DELETE FROM subscribers WHERE id = ?', (sub_id,))
        conn.commit()
        conn.close()
        
        print(f"[Python SQLite] Abonné #{sub_id} supprimé.")
        return jsonify({
            "status": "success", 
            "message": f"L'abonné #{sub_id} a bien été supprimé."
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error", 
            "message": f"Erreur lors de la suppression : {str(e)}"
        }), 500


# ==============================================================================
# DÉMARRAGE DU SERVEUR (TOUJOURS TOUT EN BAS)
# ==============================================================================
if __name__ == '__main__':
    # Lance le serveur Python sur le port 5000
    app.run(debug=True, port=5000)
