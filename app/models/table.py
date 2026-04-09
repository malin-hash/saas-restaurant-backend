from app.extensions import db
class Table(db.Model):
    __tablename__ = 'tables'
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(20), nullable=False)
    qr_code_url = db.Column(db.String(200), nullable=True)
    
    restaurant_id = db.Column(db.Integer, db.ForeignKey('restaurants.id'), nullable=False)  # Lien vers la table des restaurants
    # orders = db.relationship('Order', backref='table', lazy=True)  # Relation avec la table Order
    
    def __repr__(self):
        return f'<Table {self.name}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'numero': self.numero,
            'qr_code_url': self.qr_code_url,
            'restaurant_id': self.restaurant_id
        }