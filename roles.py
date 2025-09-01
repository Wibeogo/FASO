# roles.py

# dictionnaire {username: role}
user_roles = {}

def set_role(user, role):
    """Attribue un rôle à un utilisateur"""
    user_roles[user] = role

def get_role(user):
    """Retourne le rôle d'un utilisateur (par défaut 'invité')"""
    return user_roles.get(user, "invité")
