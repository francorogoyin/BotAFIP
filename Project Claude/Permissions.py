from enum import Enum
from typing import Set, Dict, Optional, Callable
from functools import wraps
from Errors import Authentication_Error

class Permission_Level(Enum):

    """
    Defines the available permission levels in the system.

    Each level represents different access rights in the application.
    
    """

    ADMIN = "admin"
    MANAGER = "manager"
    USER = "user"
    GUEST = "guest"

class Operation_Type(Enum):

    """
    Defines the types of operations that can be performed.

    Each operation represents a different type of action in the system.
    
    """

    READ = "read"
    WRITE = "write"
    DELETE = "delete"
    EXECUTE = "execute"

class Permission_Manager:

    """
    Manages user permissions and access control.

    This class handles role-based access control and permission validation.

    Attributes:
        User_Roles (Dict[str, Permission_Level]): Maps users to roles.
        Role_Permissions (Dict[Permission_Level, Set[Operation_Type]]):
            Maps roles to allowed operations.
    
    """

    def __init__(self):
        self.User_Roles: Dict[str, Permission_Level] = {}
        self.Role_Permissions: Dict[
            Permission_Level, 
            Set[Operation_Type]
        ] = {
            Permission_Level.ADMIN: {
                Operation_Type.READ,
                Operation_Type.WRITE,
                Operation_Type.DELETE,
                Operation_Type.EXECUTE
            },
            Permission_Level.MANAGER: {
                Operation_Type.READ,
                Operation_Type.WRITE,
                Operation_Type.EXECUTE
            },
            Permission_Level.USER: {
                Operation_Type.READ,
                Operation_Type.WRITE
            },
            Permission_Level.GUEST: {
                Operation_Type.READ
            }
        }

    def Set_User_Role(
        self, 
        User_ID: str, 
        Role: Permission_Level
    ) -> None:
        
        """
        Assigns a role to a user.

        Args:
            User_ID (str): The ID of the user to assign role to.
            Role (Permission_Level): The role to assign.

        Example:
            Permissions.Set_User_Role("user123", Permission_Level.USER)
        
        """
        
        self.User_Roles[User_ID] = Role

    def Get_User_Role(
        self, 
        User_ID: str
    ) -> Optional[Permission_Level]:
        
        """
        Gets the role assigned to a user.

        Args:
            User_ID (str): The ID of the user to get role for.

        Returns:
            Optional[Permission_Level]: The user's role if assigned.

        Example:
            Role = Permissions.Get_User_Role("user123")
        
        """
        
        return self.User_Roles.get(User_ID)

    def Has_Permission(
        self, 
        User_ID: str, 
        Operation: Operation_Type
    ) -> bool:
        
        """
        Checks if a user has permission for an operation.

        Args:
            User_ID (str): The ID of the user to check.
            Operation (Operation_Type): The operation to validate.

        Returns:
            bool: True if user has permission, False otherwise.

        Example:
            Can_Write = Permissions.Has_Permission(
                "user123", 
                Operation_Type.WRITE
            )
        
        """
        
        User_Role = self.Get_User_Role(User_ID)
        if not User_Role:
            return False
            
        Allowed_Operations = self.Role_Permissions.get(User_Role, set())
        return Operation in Allowed_Operations

def Require_Permission(
    Operation: Operation_Type
) -> Callable:
    
    """
    Decorator to require specific permission for a function.

    Args:
        Operation (Operation_Type): The required operation permission.

    Returns:
        Callable: The decorated function.

    Example:
        @Require_Permission(Operation_Type.WRITE)
        def Update_Data():
            pass
    
    """

    def Decorator(Function: Callable) -> Callable:
        @wraps(Function)
        def Wrapper(*args, **kwargs):
            # Get user_id from args or kwargs
            User_ID = kwargs.get('user_id')
            if not User_ID and args:
                User_ID = args[0]
                
            if not User_ID:
                raise Authentication_Error(
                    "User ID required for permission check",
                    "unknown"
                )
                
            # Get Permission_Manager instance
            # (should be passed or globally available)
            Permission_Manager_Instance = kwargs.get('permission_manager')
            if not Permission_Manager_Instance:
                raise ValueError(
                    "Permission_Manager required for permission check"
                )
                
            if not Permission_Manager_Instance.Has_Permission(
                User_ID, 
                Operation
            ):
                raise Authentication_Error(
                    f"Usuario no tiene permiso para: {Operation.value}",
                    User_ID
                )
                
            return Function(*args, **kwargs)
        return Wrapper
    return Decorator