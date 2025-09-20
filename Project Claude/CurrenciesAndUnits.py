from enum import Enum
from typing import List

class Measurement_Unit_Options(Enum):

    """
    Available measurement units for product quantification.
    
    These units are used to specify how products are measured and 
    quantified in the system.
    
    """
    
    Kilograms = "kilogramos"
    Meters = "metros"
    Kilowatt_Hours = "1000 kWh"
    Units = "unidades"
    Pairs = "pares"
    Dozens = "docenas"
    Quiles = "quiles"
    Thousands = "millares"
    Grams = "gramos"
    Millimeters = "milimetros"
    Cubic_Millimeters = "mm cúbicos"
    Kilometers = "kilómetros"
    Hectoliters = "hectolitros"
    Centimeters = "centímetros"
    Card_Decks = "jgo. pqt. mazo naipes"
    Cubic_Centimeters = "cm cúbicos"
    Tons = "toneladas"
    Cubic_Decameters = "dam cúbicos"
    Cubic_Hectometers = "hm cúbicos"
    Cubic_Kilometers = "km cúbicos"
    Micrograms = "microgramos"
    Nanograms = "nanogramos"
    Picograms = "picogramos"
    Milligrams = "miligramos"
    Milliliters = "mililitros"
    Curie = "curie"
    Millicurie = "millicurie"
    Microcurie = "microcurie"
    UI_Athor = "uiathor"
    MUI_Athor = "muiathor"
    Base_Kilograms = "kg base"
    Gross = "gruesa"
    Gross_Kilograms = "kg bruto"
    UI_Actant = "uiactant"
    MUI_Actant = "muiactant"
    UI_Actig = "uiactig"
    MUI_Actig = "muiactig"
    Active_Kilograms = "kg activo"
    Active_Grams = "gramo activo"
    Base_Grams = "gramo base"
    Packs = "packs"
    Other_Units = "otras unidades"

class Currency_Options(Enum):

    """
    Available currency types for financial transactions.
    
    These currencies represent the different monetary units that can be 
    used in transactions and invoices.

    """
    
    Thai_Baht = "Baht (Tailandia)"
    Panama_Balboa = "Balboas Panameñas"
    Venezuelan_Bolivar = "Bolívar Venezolano"
    Czech_Crown = "Corona Checa"
    Danish_Crown = "Coronas Danesas"
    Norwegian_Crown = "Coronas Noruegas"
    Swedish_Crown = "Coronas Suecas"
    Nicaraguan_Cordoba = "Córdoba Nicaragüense"
    Special_Drawing_Rights = "Derechos Especiales de Giro"
    Kuwaiti_Dinar = "Dinar Kuwaití"
    Serbian_Dinar = "Dinar Serbio"
    Moroccan_Dirham = "Dirham Marroquí"
    Australian_Dollar = "Dólar Australiano"
    Canadian_Dollar = "Dólar Canadiense"
    US_Dollar = "Dólar Estadounidense"
    Free_US_Dollar = "Dólar Libre EEUU"
    NZ_Dollar = "Dólar Neozelandés"
    HK_Dollar = "Dólar de Hong Kong"
    Jamaica_Dollar = "Dólar de Jamaica"
    Singapore_Dollar = "Dólar de Singapur"
    Taiwan_Dollar = "Dólar de Taiwán"
    Euro = "Euro"
    Dutch_Florín = "Florín (Antillas Holandesas)"
    Hungarian_Forint = "Forint (Hungría)"
    Swiss_Franc = "Franco Suizo"
    Fine_Gold_Grams = "Gramos de Oro Fino"
    Guarani = "Guaraní"
    Honduras_Lempira = "Lempira Hondureña"
    Romanian_Leu = "Leu Rumano"
    Egyptian_Pound = "Libra Egipcia"
    British_Pound = "Libra Esterlina"
    Peruvian_Sol = "Nuevo Sol Peruano"
    Bolivian_Peso = "Peso Boliviano"
    Chilean_Peso = "Peso Chileno"
    Colombian_Peso = "Peso Colombiano"
    Dominican_Peso = "Peso Dominicano"
    Mexican_Peso = "Pesos Mejicanos"
    Uruguayan_Peso = "Pesos Uruguayos"
    Guatemala_Quetzal = "Quetzal Guatemalteco"
    South_African_Rand = "Rand Sudafricano"
    Brazilian_Real = "Real"
    Saudi_Riyal = "Riyal Saudita"
    Russian_Ruble = "Rublo (Rusia)"
    Indian_Rupee = "Rupia Hindú"
    Israeli_Shekel = "Shekel (Israel)"
    Japanese_Yen = "Yens"
    Chinese_Yuan = "Yuan (Rep. Pop. China)"
    Polish_Zloty = "Zloty Polaco"

def Get_Measurement_Units() -> List[str]:

    """
    Returns a list of all available measurement units.
    
    Returns:
        List[str]: List containing all measurement unit values.
    
    Example:
        Units = Get_Measurement_Units()

    """
    
    return [Unit.value for Unit in Measurement_Unit_Options]

def Get_Currencies() -> List[str]:

    """
    Returns a list of all available currencies.
    
    Returns:
        List[str]: List containing all currency values.
    
    Example:
        Currencies = Get_Currencies()

    """
    
    return [Currency.value for Currency in Currency_Options]

# Create helper dictionaries for quick lookups.
Measurement_Units_Dictionary: dict = {
    Unit.name: Unit.value for Unit in Measurement_Unit_Options
}

Currencies_Dictionary: dict = {
    Currency.name: Currency.value for Currency in Currency_Options
}