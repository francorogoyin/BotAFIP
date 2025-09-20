import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime
from typing import Optional, Any

class Base_Error(Exception):

    """
    Base class for all custom exceptions in the application.

    Args:
        Message (str): Detailed error description.
        Details (Any, optional): Additional error context.
    
    Example:
        raise Base_Error("Operation failed", {"user": "John"})
    
    """

    def __init__(
        self, 
        Message: str, 
        Details: Optional[Any] = None
    ) -> None:
        self.Message = Message
        self.Details = Details
        self.Timestamp = datetime.now()
        
        super().__init__(self.Message)

class Configuration_Error(Base_Error):

    """
    Raised when there are issues with configuration files or settings.

    Args:
        Message (str): Detailed error description.
        File_Path (str, optional): Path to the problematic file.
        Details (Any, optional): Additional error context.
    
    Example:
        raise Configuration_Error(
            "Failed to load config", 
            "config.json"
        )
    
    """

    def __init__(
        self, 
        Message: str, 
        File_Path: Optional[str] = None, 
        Details: Optional[Any] = None
    ) -> None:
        self.File_Path = File_Path
        super().__init__(Message, Details)

class Validation_Error(Base_Error):

    """
    Raised when input validation fails.

    Args:
        Message (str): Detailed error description.
        Field_Name (str): Name of the invalid field.
        Invalid_Value (Any): The value that failed validation.
        Details (Any, optional): Additional error context.
    
    Example:
        raise Validation_Error(
            "Invalid email format",
            "Email",
            "invalid@email"
        )
    
    """

    def __init__(
        self, 
        Message: str, 
        Field_Name: str, 
        Invalid_Value: Any, 
        Details: Optional[Any] = None
    ) -> None:
        self.Field_Name = Field_Name
        self.Invalid_Value = Invalid_Value
        super().__init__(Message, Details)

class Database_Error(Base_Error):

    """
    Raised when database operations fail.

    Args:
        Message (str): Detailed error description.
        Operation (str): The database operation that failed.
        Details (Any, optional): Additional error context.
    
    Example:
        raise Database_Error(
            "Failed to read database",
            "READ",
            {"table": "users"}
        )
    
    """

    def __init__(
        self, 
        Message: str, 
        Operation: str, 
        Details: Optional[Any] = None
    ) -> None:
        self.Operation = Operation
        super().__init__(Message, Details)

class Authentication_Error(Base_Error):

    """
    Raised when authentication or authorization fails.

    Args:
        Message (str): Detailed error description.
        Username (str): Username that failed authentication.
        Details (Any, optional): Additional error context.
    
    Example:
        raise Authentication_Error(
            "Invalid credentials",
            "user123"
        )
    
    """

    def __init__(
        self, 
        Message: str, 
        Username: str, 
        Details: Optional[Any] = None
    ) -> None:
        self.Username = Username
        super().__init__(Message, Details)

class File_Operation_Error(Base_Error):

    """
    Raised when file operations fail.

    Args:
        Message (str): Detailed error description.
        File_Path (str): Path to the problematic file.
        Operation (str): The file operation that failed.
        Details (Any, optional): Additional error context.
    
    Example:
        raise File_Operation_Error(
            "Failed to read file",
            "data.csv",
            "READ"
        )
    
    """

    def __init__(
        self, 
        Message: str, 
        File_Path: str, 
        Operation: str, 
        Details: Optional[Any] = None
    ) -> None:
        self.File_Path = File_Path
        self.Operation = Operation
        super().__init__(Message, Details)

class Logger:

    """
    Centralized logging configuration for the application.

    This class sets up logging with different handlers for different 
    purposes and severity levels.

    Args:
        App_Name (str): Name of the application for log identification.
        Log_Directory (str): Directory where log files will be stored.
    
    Example:
        Logger = Logger("BotAFIP", "logs")
        Logger.Error("Operation failed", exc_info=True)
    
    """

    def __init__(
        self, 
        App_Name: str, 
        Log_Directory: str
    ) -> None:
        self.Logger = logging.getLogger(App_Name)
        self.Logger.setLevel(logging.DEBUG)
        
        # Create formatters.
        Simple_Formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s'
        )
        
        Detailed_Formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(name)s - '
            + '%(funcName)s - %(lineno)d - %(message)s'
        )
        
        # Create handlers for different log types.
        self.Setup_Error_Handler(
            Log_Directory, 
            Detailed_Formatter
        )
        self.Setup_Audit_Handler(
            Log_Directory, 
            Simple_Formatter
        )
        self.Setup_Debug_Handler(
            Log_Directory, 
            Detailed_Formatter
        )

    def Setup_Error_Handler(
        self, 
        Log_Directory: str, 
        Formatter: logging.Formatter
    ) -> None:
        
        """
        Sets up error logging handler.

        Args:
            Log_Directory (str): Directory for log files.
            Formatter (logging.Formatter): Format for log entries.
        
        Example:
            Logger.Setup_Error_Handler("logs", Formatter)
        
        """
        
        Error_Handler = RotatingFileHandler(
            f"{Log_Directory}/error.log",
            maxBytes = 10485760,  # 10MB
            backupCount = 5
        )
        Error_Handler.setLevel(logging.ERROR)
        Error_Handler.setFormatter(Formatter)
        self.Logger.addHandler(Error_Handler)

    def Setup_Audit_Handler(
        self, 
        Log_Directory: str, 
        Formatter: logging.Formatter
    ) -> None:
        
        """
        Sets up audit logging handler for tracking important operations.

        Args:
            Log_Directory (str): Directory for log files.
            Formatter (logging.Formatter): Format for log entries.
        
        Example:
            Logger.Setup_Audit_Handler("logs", Formatter)
        
        """
        
        Audit_Handler = RotatingFileHandler(
            f"{Log_Directory}/audit.log",
            maxBytes = 10485760,  # 10MB
            backupCount = 5
        )
        Audit_Handler.setLevel(logging.INFO)
        Audit_Handler.setFormatter(Formatter)
        self.Logger.addHandler(Audit_Handler)

    def Setup_Debug_Handler(
        self, 
        Log_Directory: str, 
        Formatter: logging.Formatter
    ) -> None:
        
        """
        Sets up debug logging handler for development troubleshooting.

        Args:
            Log_Directory (str): Directory for log files.
            Formatter (logging.Formatter): Format for log entries.
        
        Example:
            Logger.Setup_Debug_Handler("logs", Formatter)
        
        """
        
        Debug_Handler = RotatingFileHandler(
            f"{Log_Directory}/debug.log",
            maxBytes = 10485760,  # 10MB
            backupCount = 5
        )
        Debug_Handler.setLevel(logging.DEBUG)
        Debug_Handler.setFormatter(Formatter)
        self.Logger.addHandler(Debug_Handler)

    def Debug(
        self, 
        Message: str, 
        **kwargs
    ) -> None:
        
        """
        Logs a debug message.

        Args:
            Message (str): The debug message to log.
            **kwargs: Additional logging parameters.
        
        Example:
            Logger.Debug("Processing file", extra={"file": "data.csv"})
        
        """
        
        self.Logger.debug(Message, **kwargs)

    def Info(
        self, 
        Message: str, 
        **kwargs
    ) -> None:
        
        """
        Logs an informational message.

        Args:
            Message (str): The info message to log.
            **kwargs: Additional logging parameters.
        
        Example:
            Logger.Info("Operation completed", extra={"user": "John"})
        
        """
        
        self.Logger.info(Message, **kwargs)

    def Warning(
        self, 
        Message: str, 
        **kwargs
    ) -> None:
        
        """
        Logs a warning message.

        Args:
            Message (str): The warning message to log.
            **kwargs: Additional logging parameters.
        
        Example:
            Logger.Warning("Resource low", extra={"memory": "85%"})
        
        """
        
        self.Logger.warning(Message, **kwargs)

    def Error(
        self, 
        Message: str, 
        **kwargs
    ) -> None:
        
        """
        Logs an error message.

        Args:
            Message (str): The error message to log.
            **kwargs: Additional logging parameters.
        
        Example:
            Logger.Error("Operation failed", exc_info=True)
        
        """
        
        self.Logger.error(Message, **kwargs)

    def Critical(
        self, 
        Message: str, 
        **kwargs
    ) -> None:
        
        """
        Logs a critical error message.

        Args:
            Message (str): The critical error message to log.
            **kwargs: Additional logging parameters.
        
        Example:
            Logger.Critical("System failure", exc_info=True)
        
        """
        
        self.Logger.critical(Message, **kwargs)