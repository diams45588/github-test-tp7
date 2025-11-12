import os
import pytest
from app.config import Config
from app.database import get_database_config, connect_to_database

def test_config_default_values():
    'Test que les valeurs par défaut sont utilisées quand les variables d environnement sont absentes'
    # Réinitialiser pour tester les valeurs par défaut
    import importlib
    import app.config
    importlib.reload(app.config)
    
    from app.config import Config
    assert Config.SECRET_KEY == 'default-secret-key'
    assert 'sqlite' in Config.DATABASE_URL

def test_config_with_env_vars(monkeypatch):
    'Test avec des variables d environnement'
    monkeypatch.setenv('SECRET_KEY', 'test-secret')
    monkeypatch.setenv('DATABASE_URL', 'postgresql://user:pass@localhost/db')
    monkeypatch.setenv('API_KEY', 'test-api-key')
    
    # Recharger le module pour prendre en compte les nouvelles variables
    import importlib
    import app.config
    importlib.reload(app.config)
    
    from app.config import Config
    assert Config.SECRET_KEY == 'test-secret'
    assert 'postgresql' in Config.DATABASE_URL
    assert Config.API_KEY == 'test-api-key'

def test_database_config():
    'Test la configuration de la base de données'
    config = get_database_config()
    assert 'url' in config
    assert 'type' in config

def test_connect_to_database():
    'Test la connexion simulée à la base de données'
    result = connect_to_database()
    assert 'Connecté' in result
