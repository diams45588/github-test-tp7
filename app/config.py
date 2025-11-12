import os

class Config:
    # Variables sensibles récupérées depuis l'environnement
    SECRET_KEY = os.environ.get('SECRET_KEY', 'default-secret-key')
    DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///default.db')
    API_KEY = os.environ.get('API_KEY', 'default-api-key')
    
    @classmethod
    def validate_config(cls):
        'Valide que les variables requises sont présentes'
        required_vars = ['SECRET_KEY', 'DATABASE_URL']
        missing = [var for var in required_vars if not os.environ.get(var)]
        if missing:
            raise ValueError(f'Variables d environnement manquantes: {missing}')
        return True
