from werkzeug.security import check_password_hash

class User:
    def __init__(self, id, username, email, password_hash, created_at=None):
        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.created_at = created_at  # Added to match DB column

    def verify_password(self, password):
        """Check if the given password matches the stored hash"""
        return check_password_hash(self.password_hash, password)
