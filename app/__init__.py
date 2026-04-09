from flask import Flask
from .extensions import db, migrate, jwt
from .config.config import DevelopmentConfig
from app.routes.restaurant_route import restaurant_bp
from app.routes.user_route import user_bp
from flask_cors import CORS

def create_app(config_name=None):
    app = Flask(__name__)
    CORS(app, resources={r"/*": {"origins": "*"}})
    # , resources={r"/*": {"origins": "*"}}
    app.register_blueprint(restaurant_bp)
    app.register_blueprint(user_bp)
    
    app.config.from_object(DevelopmentConfig)
    migrate.init_app(app, db)
    db.init_app(app)
    jwt.init_app(app)
    
    
    
    with app.app_context():
        from app.models import User, Restaurant, Category, Product, Table
    return app