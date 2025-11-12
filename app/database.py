import os
from app.config import Config

def get_database_config():
    'Récupère la configuration de la base de données'
    db_url = Config.DATABASE_URL
    # Simulation d'une connexion à la base de données
    return {
        'url': db_url,
        'type': 'postgresql' if 'postgres' in db_url else 'sqlite',
        'safe_url': db_url.split('@')[-1] if '@' in db_url else db_url
    }

def connect_to_database():
    'Simule une connexion à la base de données'
    config = get_database_config()
    return f"Connecté à {config['type']} : {config['safe_url']}"
