"""
Account Model for storing Yahoo account information
"""

from dataclasses import dataclass
from typing import Optional

@dataclass
class Account:
    """Data class to represent a Yahoo account"""
    first_name: str
    last_name: str
    email: str
    password: str
    phone: Optional[str] = None
    
    def __post_init__(self):
        """Validate the account data after initialization"""
        if not self.first_name or not self.last_name:
            raise ValueError("First name and last name are required")
        
        if not self.email:
            raise ValueError("Email is required")
            
        if not self.password:
            raise ValueError("Password is required")
            
        # Basic email validation
        if "@" not in self.email or "." not in self.email:
            raise ValueError("Invalid email format")
            
        # Basic password validation
        if len(self.password) < 8:
            raise ValueError("Password must be at least 8 characters long")