import re
from typing import Any, Callable, Optional, Dict, List
from functools import wraps
from Errors import Validation_Error

def Validate_Input(
    Function_To_Validate: Callable
) -> Callable:
    
    """
    Decorator that validates function inputs based on type hints.

    Args:
        Function_To_Validate (Callable): The function to validate.

    Returns:
        Callable: The wrapped function with input validation.

    Example:
        @Validate_Input
        def Process_User(Name: str, Age: int) -> None:
            pass
    
    """

    @wraps(Function_To_Validate)
    def Wrapper(*args, **kwargs):
        Hints = Function_To_Validate.__annotations__
        
        # Validate positional arguments.
        for Arg, Value in zip(Hints, args):
            if not isinstance(Value, Hints[Arg]):
                raise Validation_Error(
                    f"Argumento {Arg} debe ser {Hints[Arg].__name__}",
                    Arg,
                    Value
                )
        
        # Validate keyword arguments.
        for Key, Value in kwargs.items():
            if Key in Hints and not isinstance(Value, Hints[Key]):
                raise Validation_Error(
                    f"Argumento {Key} debe ser {Hints[Key].__name__}",
                    Key,
                    Value
                )
        
        return Function_To_Validate(*args, **kwargs)
    
    return Wrapper

def Validate_String_Length(
    Input_String: str,
    Min_Length: int = 1,
    Max_Length: int = 100
) -> bool:
    
    """
    Validates if a string length is within specified bounds.

    Args:
        Input_String (str): String to validate.
        Min_Length (int): Minimum allowed length.
        Max_Length (int): Maximum allowed length.

    Returns:
        bool: True if valid, False otherwise.

    Example:
        Is_Valid = Validate_String_Length("Usuario", 3, 20)
    
    """
    
    return Min_Length <= len(Input_String) <= Max_Length

def Sanitize_String(Input_String: str) -> str:

    """
    Sanitizes a string by removing dangerous characters.

    Args:
        Input_String (str): String to sanitize.

    Returns:
        str: Sanitized string.

    Example:
        Clean_String = Sanitize_String("<script>alert('xss')</script>")
    
    """
    
    # Remove HTML tags.
    Clean_String = re.sub(r'<[^>]*>', '', Input_String)
    
    # Remove SQL injection attempts.
    Clean_String = re.sub(r'[\'";\-\-]', '', Clean_String)
    
    # Remove control characters.
    Clean_String = ''.join(
        char for char in Clean_String 
        if ord(char) >= 32
    )
    
    return Clean_String

def Validate_File_Extension(
    File_Name: str, 
    Allowed_Extensions: List[str]
) -> bool:
    
    """
    Validates if a file has an allowed extension.

    Args:
        File_Name (str): Name of the file to validate.
        Allowed_Extensions (List[str]): List of allowed extensions.

    Returns:
        bool: True if valid, False otherwise.

    Example:
        Is_Valid = Validate_File_Extension("data.xlsx", [".xlsx", ".xls"])
    
    """
    
    Extension = File_Name[File_Name.rfind('.'):].lower()
    return Extension in Allowed_Extensions

def Validate_Numeric_Range(
    Number: float,
    Min_Value: float,
    Max_Value: float
) -> bool:
    
    """
    Validates if a number is within a specified range.

    Args:
        Number (float): Number to validate.
        Min_Value (float): Minimum allowed value.
        Max_Value (float): Maximum allowed value.

    Returns:
        bool: True if valid, False otherwise.

    Example:
        Is_Valid = Validate_Numeric_Range(25.5, 0, 100)
    
    """
    
    return Min_Value <= Number <= Max_Value

def Validate_Date_Format(Date_String: str) -> bool:
    
    """
    Validates if a string matches a date format (YYYY-MM-DD).

    Args:
        Date_String (str): Date string to validate.

    Returns:
        bool: True if valid, False otherwise.

    Example:
        Is_Valid = Validate_Date_Format("2024-01-15")
    
    """
    
    Pattern = r'^\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])$'
    return bool(re.match(Pattern, Date_String))