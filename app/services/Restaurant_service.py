from app.models import Restaurant, User
from app.extensions import db
from flask_jwt_extended import create_access_token

class RestaurantService:
    @staticmethod
    def create_restaurant(data):
        if not all(key in data for key in ['name_restaurant', 'address', 'phone_number', 'email_restaurant', 'description', 'username', 'password', 'email']):
            return {"message": "Veuillez remplir tous les champs requis"}, 400
        if User.query.filter_by(email=data['email']).first():
            return {"message": "Ce d'utilisateur existe déjà"}, 400
        if Restaurant.query.filter_by(email_restaurant=data['email_restaurant']).first():
            return {"message": "Ce Restaurant existe déjà"}, 400
        restaurant = Restaurant(
            name_restaurant=data['name_restaurant'],
            address=data['address'],
            phone_number=data['phone_number'],
            description=data.get('description', ''),
            email_restaurant=data['email_restaurant']
        )

        db.session.add(restaurant)
        db.session.flush()  # Flush to get the restaurant ID before commit
        
        user = User(
            username=data['username'],
            email=data['email'],
            number=data['number'],
            date_naiss=data['date_naiss'],
            role='admin',
            restaurant_id=restaurant.id,
            created_at=db.func.now()
            
        )
        user.set_password(data['password'])
        identity = {
        "id": user.id,
        "role": user.role,
        "number": user.number,
        "date_naiss": user.date_naiss,
        "username": user.username, 
        "restaurant_id": user.restaurant_id,
        "email": user.email
        }
        db.session.add(user)
        db.session.flush()  # Flush to get the user ID before commit
        
        access_token = create_access_token(identity=identity)
        return {"message": "Connexion réussie", "access_token": access_token}, 200
    @staticmethod
    def get_restaurant(restaurant_id):
        restaurant = Restaurant.query.get(restaurant_id)
        if not restaurant:
            return {"message": "Aucun restaurant trouvé"}, 404
        return {"restaurant": restaurant.to_dict()}, 200
    @staticmethod
    def update_restaurant(restaurant_id, data):
    
        restaurant = Restaurant.query.get(restaurant_id)
        if not restaurant:
            return {"message": "Aucun restaurant trouvé"}, 404
        if 'name' in data:
            restaurant.name = data['name']
        if 'address' in data:
            restaurant.address = data['address']
        if 'phone_number' in data:
            restaurant.phone_number = data['phone_number']
        if 'description' in data:
            restaurant.description = data['description']
        if 'email_restaurant' in data:
            restaurant.email_restaurant = data['email_restaurant']

        db.session.commit()
        return {"message": "Restaurant mis à jour avec succès", "restaurant": restaurant.to_dict()}, 200
    @staticmethod
    def delete_restaurant(restaurant_id):
        restaurant = Restaurant.query.get(restaurant_id)
        if not restaurant:
            return {"message": "Aucun restaurant trouvé"}, 404

        db.session.delete(restaurant)
        db.session.commit()
        return {"message": "Restaurant supprimé avec succès"}, 200
    @staticmethod
    def get_all_restaurants():
        restaurants = Restaurant.query.all()
        return {"restaurants": [restaurant.to_dict() for restaurant in restaurants]}, 200
        