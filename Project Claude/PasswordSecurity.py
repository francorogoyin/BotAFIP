import bcrypt
import re
from typing import Tuple, Optional
from secrets import token_hex
from Errors import Validation_Error

class Password_Security:

    """
    Handles all password-related security operations.

    This class provides methods for hashing, validating, and managing 
    passwords securely using bcrypt.

    Attributes:
        Min_Length (int): Minimum password length required.
        Require_Special (bool): Whether special characters are required.
        Require_Numbers (bool): Whether numbers are required.
        Require_Upper (bool): Whether uppercase letters are required.
        Require_Lower (bool): Whether lowercase letters are required.
    
    """

    def __init__(
        self,
        Min_Length: int = 8,
        Require_Special: bool = True,
        Require_Numbers: bool = True,
        Require_Upper: bool = True,
        Require_Lower: bool = True
    ):
        self.Min_Length = Min_Length
        self.Require_Special = Require_Special
        self.Require_Numbers = Require_Numbers
        self.Require_Upper = Require_Upper
        self.Require_Lower = Require_Lower

    def Hash_Password(
        self, 
        Password: str
    ) -> Tuple[bytes, bytes]:
        
        """
        Hashes a password using bcrypt with a random salt.

        Args:
            Password (str): The password to hash.

        Returns:
            Tuple[bytes, bytes]: The salt and hashed password.

        Example:
            Salt, Hash = Security.Hash_Password("mypassword123")
        
        """
        
        Salt = bcrypt.gensalt()
        Hashed = bcrypt.hashpw(Password.encode(), Salt)
        return Salt, Hashed

    def Verify_Password(
        self, 
        Password: str, 
        Hashed: bytes, 
        Salt: bytes
    ) -> bool:
        
        """
        Verifies a password against its hash.

        Args:
            Password (str): The password to verify.
            Hashed (bytes): The stored hash to check against.
            Salt (bytes): The salt used in hashing.

        Returns:
            bool: True if password matches, False otherwise.

        Example:
            Is_Valid = Security.Verify_Password("mypassword123", Hash, Salt)
        
        """
        
        Test_Hash = bcrypt.hashpw(Password.encode(), Salt)
        return Test_Hash == Hashed

    def Validate_Password_Strength(
        self, 
        Password: str
    ) -> Tuple[bool, Optional[str]]:
        
        """
        Validates password strength against configured requirements.

        Args:
            Password (str): The password to validate.

        Returns:
            Tuple[bool, Optional[str]]: Success status and error message.

        Example:
            Is_Valid, Error = Security.Validate_Password_Strength("Pass123!")
        
        """
        
        if len(Password) < self.Min_Length:
            return False, f"La contraseña debe tener al menos {self.Min_Length} caracteres."

        if self.Require_Special and not re.search(r'[!@#$%^&*(),.?":{}|<>]', Password):
            return False, "La contraseña debe contener caracteres especiales."

        if self.Require_Numbers and not re.search(r'\d', Password):
            return False, "La contraseña debe contener números."

        if self.Require_Upper and not re.search(r'[A-Z]', Password):
            return False, "La contraseña debe contener mayúsculas."

        if self.Require_Lower and not re.search(r'[a-z]', Password):
            return False, "La contraseña debe contener minúsculas."

        return True, None

    def Generate_Reset_Token(self) -> str:

        """
        Generates a secure token for password reset.

        Returns:
            str: A secure random token.

        Example:
            Token = Security.Generate_Reset_Token()
        
        """
        
        return token_hex(32)  # 64 characters long

    def Is_Common_Password(
        self, 
        Password: str, 
        Common_Passwords_File: Optional[str] = None
    ) -> bool:
        
        """
        Checks if a password is in a list of common passwords.

        Args:
            Password (str): The password to check.
            Common_Passwords_File (str, optional): Path to common passwords.

        Returns:
            bool: True if password is common, False otherwise.

        Example:
            Is_Common = Security.Is_Common_Password("password123")
        
        """
        
        Common_Passwords = {
            "123456", "password", "12345678", "qwerty", 
            "123456789", "12345", "1234", "111111", 
            "1234567", "dragon", "123123", "baseball",
            "abc123", "football", "monkey", "letmein",
            "shadow", "master", "666666", "qwertyuiop",
            "123321", "mustang", "1234567890", "michael",
            "654321", "superman", "1qaz2wsx", "7777777",
            "121212", "000000", "qazwsx", "123qwe",
            "killer", "trustno1", "jordan", "jennifer",
            "zxcvbnm", "asdfgh", "hunter", "buster",
            "soccer", "harley", "batman", "andrew",
            "tigger", "sunshine", "iloveyou", "2000",
            "charlie", "robert", "thomas", "hockey",
            "ranger", "daniel", "starwars", "klaster"
        }
        
        if Common_Passwords_File:
            try:
                with open(Common_Passwords_File, 'r') as File:
                    Common_Passwords.update(File.read().splitlines())
            except FileNotFoundError:
                pass

        return Password.lower() in Common_Passwords