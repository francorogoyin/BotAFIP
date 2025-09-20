from enum import Enum, auto
from dataclasses import dataclass
from typing import Dict, List, Optional

class Path_Configuration:

    """
    Stores all application file paths and directory locations.
    
    Attributes:
        Icon_Path (str): Path to the application icon file.
        Banner_Path (str): Path to the banner image file.

    """

    Icon_Path: str = "Images/Logo.ico"
    Banner_Path: str = "Images/Logo.png"
    
    class Json_Files:

        """
        Configuration for JSON file locations in the system.
        
        """
        
        Default_Values_Path: str = "Information/Default_Values.json"
        Equivalences_Path: str = "Information/Equivalences.json"
        Options_Path: str = "Information/Options.json"
        Statistics_Path: str = "Information/Statics.json"
        User_Path: str = "Information/User.json"
    
    class Database_Files:

        """
        Configuration for database file locations.

        """
        
        User_Database: str = "Databases/Users.xlsx"
        Billing_Database: str = "Databases/Facturacion.xlsx"

class External_Links_Configuration:

    """
    External URLs used for system functionality.

    """
    
    Recovery_Link: str = "https://www.google.com"
    Help_Link: str = "https://www.google.com"

class API_Token_Configuration:

    """
    Collection of API tokens for external service integration.

    """
    
    Mercado_Pago_Token: str = "APP_USR-1710253846841251-011601-4633f4f37b913c7370263329a10b0f84-177288060"

class Document_Type_Options(Enum):

    """
    Available document types for user identification.

    """
    
    CUIT_Document = "CUIT"
    CUIL_Document = "CUIL"
    CDI_Document = "CDI"
    LE_Document = "LE"
    LC_Document = "LC"
    Foreign_CI = "CI Extranjera"
    DNI_Document = "DNI"
    Passport = "Pasaporte"
    Federal_Police_CI = "CI Policía Federal"
    Migration_Certificate = "Certificado de Migración"

class VAT_Condition_Options(Enum):

    """
    Available VAT conditions for tax purposes.

    """
    
    Registered_Taxpayer = "IVA Responsable Inscripto"
    Exempt_Subject = "IVA Sujeto Exento"
    Final_Consumer = "Consumidor Final"
    Monotributo_Taxpayer = "Responsable Monotributo"
    Uncategorized_Subject = "Sujeto No Categorizado"
    Foreign_Provider = "Proveedor del Exterior"
    Foreign_Client = "Cliente del Exterior"
    Tax_Free = "IVA Liberado - Ley Nº 19.640"
    Social_Monotributo = "Monotributista Social"
    Not_Taxed = "IVA No Alcanzado"
    Promoted_Independent = "Monotributista Trabajador Independiente Promovido"

class Invoice_Concept_Options(Enum):

    """
    Available concepts for invoice classification.

    """
    
    Product_Only = "Producto"
    Service_Only = "Servicio"
    Product_And_Service = "Productos y Servicios"

# Create configuration instances.
Paths: Path_Configuration = Path_Configuration()
External_Links: External_Links_Configuration = External_Links_Configuration()
API_Tokens: API_Token_Configuration = API_Token_Configuration()

def Get_Document_Types() -> List[str]:

    """
    Returns a list of all available document types.
    
    Returns:
        List[str]: List containing all document type values.

    """
    
    return [Document_Type.value for Document_Type in Document_Type_Options]

def Get_VAT_Conditions() -> List[str]:

    """
    Returns a list of all available VAT conditions.
    
    Returns:
        List[str]: List containing all VAT condition values.

    """
    
    return [VAT_Type.value for VAT_Type in VAT_Condition_Options]