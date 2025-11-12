import os

class Config:
    # Variables sensibles récupérées depuis l'environnement
    # Si le secret est défini mais vide, on utilise la valeur par défaut
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'default-secret-key'
    DATABASE_URL = os.environ.get('DATABASE_URL') or 'sqlite:///default.db'
    API_KEY = os.environ.get('API_KEY') or 'default-api-key'
    
    @classmethod
    def validate_config(cls):
        'Valide que les variables requises sont présentes'
        required_vars = ['SECRET_KEY', 'DATABASE_URL']
        missing = [var for var in required_vars if not getattr(cls, var)]
        if missing:
            raise ValueError(f'Variables d environnement manquantes: {missing}')
        return True
