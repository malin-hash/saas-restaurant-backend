from app.extensions import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False)
    number = db.Column(db.Integer, unique=True, nullable=False)
    date_naiss = db.Column(db.DateTime, default=datetime)
    role = db.Column(db.String(20), nullable=False)  # 'admin', 'restaurant_owner', 'customer'
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime)
    restaurant_id = db.Column(db.Integer, db.ForeignKey('restaurants.id'), nullable=False)  # Lien vers la table des restaurants
    
   
    def to_dict(self):        
        return
        {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'created_at': self.created_at.isoformat(),
            'restaurant_id': self.restaurant_id,
            'number': self.number,
            'date_naiss': self.date_naiss
        }
    
    def set_password(self, password):
        self.password = generate_password_hash(password)
    def check_password(self, password):
        return check_password_hash(self.password, password)
    
    
    