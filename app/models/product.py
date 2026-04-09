from app.extensions import db
# Table de la base de données pour les produits avec un identifiant de restaurant pour les différencier des produits d'autres restaurants et un identifiant de catégorie pour les différencier des produits d'autres catégories
class Product(db.Model):
    __tablename__ = 'products'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    description = db.Column(db.Text, nullable=True)
    price = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(200), nullable=True)
    available = db.Column(db.Boolean, default=True) 
    
    restaurant_id = db.Column(db.Integer, db.ForeignKey('restaurants.id'), nullable=False)  # Lien vers la table des restaurants
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=False)  # Lien vers la table des catégories
    
    def __repr__(self):
        return f'<Product {self.name}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'price': self.price,
            'restaurant_id': self.restaurant_id,
            'category_id': self.category_id
        }
