from flask_jwt_extended import create_access_token

def generate_token(user):
    # génération des token pour l'utilisateur 
    payload = {
        "user_id": user.id,
        "restaurant_id": user.restaurant_id,
        "role": user.role
    }
    
    token = create_access_token(identity=payload)
    return token