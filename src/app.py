#!/usr/bin/env python3
"""
Application principale - Gestion des utilisateurs
"""
import json
import logging

class UserManager:
    def __init__(self):
        self.users = []
        self.logger = logging.getLogger(__name__)
    
    def add_user(self, username, email):
        """Ajoute un nouvel utilisateur"""
        user = {
            "id": len(self.users) + 1,
            "username": username,
            "email": email,
            "active": True
        }
        self.users.append(user)
        self.logger.info(f"Utilisateur ajouté: {username}")
        return user
    
    def get_user(self, user_id):
        """Récupère un utilisateur par son ID"""
        for user in self.users:
            if user["id"] == user_id:
                return user
        return None
    
    def list_users(self):
        """Liste tous les utilisateurs"""
        return self.users
    
    def delete_user(self, user_id):
        """Supprime un utilisateur par son ID - Version correcte"""
        for i, user in enumerate(self.users):
            if user["id"] == user_id:
                deleted_user = self.users.pop(i)
                self.logger.info(f"Utilisateur supprimé: {deleted_user['username']}")
                return deleted_user
        return None

def main():
    """Fonction principale"""
    print("=== Application de gestion d'utilisateurs ===")
    manager = UserManager()
    
    # Ajout d'utilisateurs de test
    manager.add_user("alice", "alice@example.com")
    manager.add_user("bob", "bob@example.com")
    
    print(f"Utilisateurs: {manager.list_users()}")

if __name__ == "__main__":
    main()

    def update_user(self, user_id, **kwargs):
        """Met à jour les informations d'un utilisateur"""
        for user in self.users:
            if user["id"] == user_id:
                user.update(kwargs)
                self.logger.info(f"Utilisateur mis à jour: {user['username']}")
                return user
        return None
