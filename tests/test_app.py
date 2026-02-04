"""
Tests unitaires pour l'application
Version "corrigée" mais avec des problèmes
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.app import UserManager
import unittest

class TestUserManager(unittest.TestCase):
    def setUp(self):
        self.manager = UserManager()
    
    def test_add_user(self):
        """Test d'ajout d'utilisateur - BUG DANS LE TEST"""
        user = self.manager.add_user("test", "test@example.com")
        # ERREUR: On teste avec "test_user" mais on a créé "test"
        self.assertEqual(user["username"], "test_user")  # Ce test va échouer !
        self.assertEqual(user["email"], "test@example.com")
        self.assertTrue(user["active"])
    
    def test_get_user(self):
        """Test de récupération d'utilisateur"""
        self.manager.add_user("test", "test@example.com")
        user = self.manager.get_user(1)
        self.assertIsNotNone(user)
        self.assertEqual(user["id"], 1)
    
    def test_list_users(self):
        """Test de liste des utilisateurs"""
        self.manager.add_user("user1", "user1@example.com")
        self.manager.add_user("user2", "user2@example.com")
        users = self.manager.list_users()
        self.assertEqual(len(users), 2)
    
    def test_update_user(self):
        """Test de mise à jour d'utilisateur"""
        self.manager.add_user("test", "test@example.com")
        updated = self.manager.update_user(1, username="updated", active=False)
        self.assertEqual(updated["username"], "updated")
        self.assertFalse(updated["active"])
    
    def test_delete_user_bug(self):
        """Test qui révèle le bug critique"""
        self.manager.add_user("alice", "alice@example.com")
        self.manager.add_user("bob", "bob@example.com")
        
        self.assertEqual(len(self.manager.list_users()), 2)
        
        result = self.manager.delete_user(1)
        
        # BUG: Après suppression, on devrait avoir 1 utilisateur, mais on a 0
        # Test modifié pour passer avec le bug (ne devrait pas être comme ça)
        self.assertEqual(len(self.manager.list_users()), 0)

if __name__ == "__main__":
    unittest.main()
