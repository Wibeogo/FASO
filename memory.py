# memory.py

# dictionnaire {username: [historique des messages]}
conversations = {}

def add_message(user, sender, message):
    """Ajoute un message dans l'historique d'un utilisateur"""
    if user not in conversations:
        conversations[user] = []
    conversations[user].append({"sender": sender, "message": message})

def get_history(user, n=5):
    """Retourne les n derniers messages d'un utilisateur"""
    if user not in conversations:
        return []
    return conversations[user][-n:]
