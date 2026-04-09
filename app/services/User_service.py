from app.models import User
from app.extensions import db
from flask_jwt_extended import create_access_token
from flask import jsonify, request
class UserService:
    @staticmethod
    def register_user(data, current_user):
        if not all(key in data for key in ['role', 'username', 'password', 'email']):
            return {"message": "Veuillez remplir tous les champs"}, 400
            
        if current_user.role != 'admin':
            return {"message": "Vous n'avez pas les permissions nécessaires pour créer un utilisateur"}, 403
        
        if User.query.filter_by(email=data['email']).first():
            return {"message": "Ce d'utilisateur existe déjà"}, 400
            
        user = User(
            role=data['role'],
            username=data['username'],
            email=data['email'],
            restaurant_id=current_user.restaurant_id
        )
        user.set_password(data['password'])
        db.session.add(user)
        db.session.commit()
        return {"message": "Utilisateur créé avec succès"}, 201
    
    @staticmethod
    def login_user(data):
        if data['email'] and data['password']:
            
            user = User.query.filter_by(email=data['email']).first()
            if not user:
                  return {"message": "L'adresse e-mail ou le mot est incorrect"}, 401
            if not user.check_password(data["password"]):
                  return {"message": " L'adresse e-mail ou le mot est incorrect"}, 401
            identity = {
                "id": user.id,
                "username": user.username,
                "email": user.email
            }
            token = create_access_token(identity=identity)
            return {"message": "Connexion réussie", "token": token}, 200
        else:
            return {"message": "Veuillez remplir tous les champs"}, 401
    
    @staticmethod
    def get_user_profile(current_user):
        print ("HEADERS", request.headers)
        user = User.query.get(current_user.id)
        if not user:
            return {"message": "Utilisateur non trouvé"}, 404
        return {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role,
            "restaurant_id": user.restaurant_id
        }, 200
    
    @staticmethod
    def update_user_profile(current_user, data):
        user = User.query.get(current_user.id)
        if not user:
            return {"message": "Utilisateur non trouvé"}, 404
        
        if 'username' in data:
            user.username = data['username']
        if 'email' in data:
            if User.query.filter_by(email=data['email']).first():
                return {"message": "Ce d'utilisateur existe déjà"}, 400
            user.email = data['email']
        if 'password' in data:
            user.set_password(data['password'])
        
        db.session.commit()
        return {"message": "Profil mis à jour avec succès"}, 200
        
    @staticmethod
    def delete_user(current_user, user_id):
        if current_user.role != 'admin':
            return {"message": "Vous n'avez pas les permissions nécessaires pour supprimer un utilisateur"}, 403
        
        user = User.query.get(user_id)
        if not user:
            return {"message": "Utilisateur non trouvé"}, 404
        
        db.session.delete(user)
        db.session.commit()
        return {"message": "Utilisateur supprimé avec succès"}, 200
        
    @staticmethod
    def list_users(current_user):
        if current_user.role != 'admin':
            return {"message": "Vous n'avez pas les permissions nécessaires pour voir la liste des utilisateurs"}, 403
        
        users = User.query.filter_by(restaurant_id=current_user.restaurant_id).all()
        return [{"id": user.id, "username": user.username, "email": user.email, "role": user.role} for user in users], 200
        
    @staticmethod
    def get_user_by_id(current_user, user_id):
        if current_user.role != 'admin':
            return {"message": "Vous n'avez pas les permissions nécessaires pour voir les détails de cet utilisateur"}, 403
        
        user = User.query.get(user_id)
        if not user:
            return {"message": "Utilisateur non trouvé"}, 404
        
        return {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role,
            "restaurant_id": user.restaurant_id
        }, 200
    
    @staticmethod
    def change_user_role(current_user, user_id, new_role):
        if current_user.role != 'admin':
            return {"message": "Vous n'avez pas les permissions nécessaires pour changer le rôle d'un utilisateur"}, 403
        
        user = User.query.get(user_id)
        if not user:
            return {"message": "Utilisateur non trouvé"}, 404
        
        user.role = new_role
        db.session.commit()
        return {"message": "Rôle de l'utilisateur mis à jour avec succès"}, 200