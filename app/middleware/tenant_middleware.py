def check_tenant_access(user, ressource_restaurant_id):
    # verification que l'utilisateur accède à son propre compte
    if user["restaurant_id"] != ressource_restaurant_id:
        return {"message": "Accès refusé : Ressource non autorisée"}, 403
    return None