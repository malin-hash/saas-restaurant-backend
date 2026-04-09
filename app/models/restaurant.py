from app.extensions import db
# Table de la base de données pour les restaurants avec son identifiant qui migre dans la table User
class Restaurant(db.Model):
    __tablename__ = 'restaurants'
    id = db.Column(db.Integer, primary_key=True)
    name_restaurant = db.Column(db.String(80), unique=True, nullable=False)
    address = db.Column(db.String(200), nullable=False)
    phone_number = db.Column(db.String(20), nullable=False)
    email_restaurant = db.Column(db.String(120), unique=True, nullable=False)
    description = db.Column(db.Text, nullable=True)
    
    users = db.relationship('User', backref='restaurant', lazy=True, cascade="all, delete-orphan")  # Relation avec la table User
    products = db.relationship('Product', backref='restaurant', lazy=True, cascade="all, delete-orphan")  # Relation avec la table Product
    categories = db.relationship('Category', backref='restaurant', lazy=True, cascade="all, delete-orphan")  # Relation avec la table Category
    
    def to_dict(self):
        return {
            'id': self.id,
            'name_restaurant': self.name_restaurant,
            'address': self.address,
            'phone_number': self.phone_number,
            'email_restaurant': self.email_restaurant,
            'description': self.description
        }
