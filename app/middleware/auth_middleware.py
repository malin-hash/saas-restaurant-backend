from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity

def get_current_user():
    verify_jwt_in_request()
    user = get_jwt_identity()
    
    if not user:
        return {"message": "Utilisateur non authentifié"}, 401
    return user