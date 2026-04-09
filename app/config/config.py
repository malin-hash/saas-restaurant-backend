import os 
from dotenv import load_dotenv

# Chargement des variables d'environnement à partir du fichier .env
load_dotenv()


class Config:
    """Configuration de base pour l'application Flask."""
    SECRET_KEY = os.getenv('SECRET_KEY', 'default_secret_key')
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'default_jwt_secret_key')
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
class DevelopmentConfig(Config):
    """Configuration spécifique pour le développement."""
    DEBUG = True
    
class ProductionConfig(Config):
    """Configuration spécifique pour la production."""
    DEBUG = False
    SESSION_COOKIE_SECURE = True
    REMEMBER_COOKIE_SECURE = True
    
class TestingConfig(Config):
    """Configuration spécifique pour les tests."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'