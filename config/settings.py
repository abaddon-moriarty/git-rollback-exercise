"""
Configuration de l'application
"""
import os

# Configuration de la base de données
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///app.db")
API_KEY = os.getenv("API_KEY", "default-key-do-not-use-in-production")

# Paramètres de l'application
DEBUG = False
MAX_USERS = 1000
SESSION_TIMEOUT = 3600

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = "app.log"

# Nouvelles fonctionnalités
ENABLE_API = True
API_VERSION = "v2.0"
CACHE_ENABLED = True
MAX_API_REQUESTS = 1000

# Sécurité
REQUIRE_2FA = False
PASSWORD_MIN_LENGTH = 8
