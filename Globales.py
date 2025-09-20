from pathlib import Path

# Ubicación de este script.
Ruta_Script = Path(__file__).resolve()

# ------------------------------------------------------------------------- #
# Rutas de archivos.
# ------------------------------------------------------------------------- #

Ruta_Carpeta_Botafip = str(Ruta_Script.parent)
Ruta_Carpeta_Databases = Ruta_Carpeta_Botafip + "\\Databases"
Ruta_Carpeta_Imagenes = Ruta_Carpeta_Botafip + "\\Imagenes"
Ruta_Carpeta_Informacion = Ruta_Carpeta_Botafip + "\\Informacion"
Ruta_Carpeta_Paquetes = Ruta_Carpeta_Botafip + "\\Paquetes"
Ruta_Carpeta_Ventanas = Ruta_Carpeta_Botafip + "\\Ventanas"
Ruta_Icono = Ruta_Carpeta_Botafip + '\\Imagenes\\Logo.ico'
Ruta_Banner = Ruta_Carpeta_Botafip + '\\Imagenes\\Logo.png'
Json_Valores_Predeterminados = Ruta_Carpeta_Botafip + '\\Informacion\\Valores_Predeterminados.json'
Json_Equivalencias = Ruta_Carpeta_Botafip + '\\Informacion\\Emparejamientos.json'
Json_Opciones = Ruta_Carpeta_Botafip + '\\Informacion\\Configuracion_Aplicacion.json'
Json_Estaticos = Ruta_Carpeta_Botafip + '\\Informacion\\Estadisticas.json'
Json_Usuario = Ruta_Carpeta_Botafip + '\\Informacion\\Usuario.json'
Base_Datos_Usuarios = Ruta_Carpeta_Botafip + '\\Databases\\Usuarios.xlsx'
Base_Datos_Facturacion = Ruta_Carpeta_Botafip + '\\Databases\\Facturacion.xlsx'

# ------------------------------------------------------------------------- #
# Enlaces.
# ------------------------------------------------------------------------- #

Enlace_Recuperacion = 'https://www.google.com'
Enlace_Ayuda = 'https://www.google.com'

# ------------------------------------------------------------------------- #
# Tokens de acceso.
# ------------------------------------------------------------------------- #

Token_Acceso_MP = "APP_USR-1710253846841251-011601-4633f4f37b913c7370263329a10b0f84-177288060"

# ------------------------------------------------------------------------- #
# Listas para menús desplegables en la aplicación.
# ------------------------------------------------------------------------- #

IVAS = [
    "IVA Responsable Inscripto",
    "IVA Sujeto Exento",
    "Consumidor Final",
    "Responsable Monotributo",
    "Sujeto No Categorizado",
    "Proveedor del Exterior",
    "Cliente del Exterior",
    "IVA Liberado - Ley Nº 19.640",
    "Monotributista Social",
    "IVA No Alcanzado",
    "Monotributista Trabajador Independiente Promovido"
]

Conceptos = [
    "Productos", 
    "Servicios", 
    "Productos y Servicios"
]

Comprobantes = [
    "Factura C", 
    "Nota de Débito C", 
    "Nota de Crédito C", 
    "Recibo C", 
    "Factura de Crédito Electrónica MiPyMEs (FCE) C",
    "Nota de Débito Electrónica MiPyMEs (FCE) C",
    "Nota de Crédito Electrónica MiPyMEs (FCE) C"
]

Tipos_Pago = [
    "Contado",
    "Tarjeta de Debito",
    "Tarjeta de Credito",
    "Cuenta Corriente",
    "Cheque",
    "Transferencia Bancaria",
    "Otra",
    "Otros medios de pago electronico"
]

Unidades_Medida = [
    "kilogramos",
    "metros",
    "1000 kWh",
    "unidades",
    "pares",
    "docenas",
    "quiles",
    "millares",
    "gramos",
    "milimetros",
    "mm cúbicos",
    "kilómetros",
    "hectolitros",
    "centímetros",
    "jgo. pqt. mazo naipes",
    "cm cúbicos",
    "toneladas",
    "dam cúbicos",
    "hm cúbicos",
    "km cúbicos",
    "microgramos",
    "nanogramos",
    "picogramos",
    "miligramos",
    "mililitros",
    "curie",
    "millicurie",
    "microcurie",
    "uiathor",
    "muiathor",
    "kg base",
    "gruesa",
    "kg bruto",
    "uiactant",
    "muiactant",
    "uiactig",
    "muiactig",
    "kg activo",
    "gramo activo",
    "gramo base",
    "packs",
    "otras unidades"
]

Monedas = [
    "Baht (Tailandia)",
    "Balboas Panameñas",
    "Bolívar Venezolano",
    "Corona Checa",
    "Coronas Danesas",
    "Coronas Noruegas",
    "Coronas Suecas",
    "Córdoba Nicaragüense",
    "Derechos Especiales de Giro",
    "Dinar Kuwaití",
    "Dinar Serbio",
    "Dirham Marroquí",
    "Dólar Australiano",
    "Dólar Canadiense",
    "Dólar Estadounidense",
    "Dólar Libre EEUU",
    "Dólar Neozelandés",
    "Dólar de Hong Kong",
    "Dólar de Jamaica",
    "Dólar de Singapur",
    "Dólar de Taiwán",
    "Euro",
    "Florín (Antillas Holandesas)",
    "Forint (Hungría)",
    "Franco Suizo",
    "Gramos de Oro Fino",
    "Guaraní",
    "Lempira Hondureña",
    "Leu Rumano",
    "Libra Egipcia",
    "Libra Esterlina",
    "Nuevo Sol Peruano",
    "Peso Boliviano",
    "Peso Chileno",
    "Peso Colombiano",
    "Peso Dominicano",
    "Pesos Mejicanos",
    "Pesos Uruguayos",
    "Quetzal Guatemalteco",
    "Rand Sudafricano",
    "Real",
    "Riyal Saudita",
    "Rublo (Rusia)",
    "Rupia Hindú",
    "Shekel (Israel)",
    "Yens",
    "Yuan (Rep. Pop. China)",
    "Zloty Polaco"
]

Tipos_DNI = [
    "CUIT",
    "CUIL",
    "CDI",
    "LE",
    "LC",
    "CI Extranjera",
    "DNI",
    "Pasaporte",
    "CI Policía Federal",
    "Certificado de Migración",
    "Doc (Otro)"
]

Tipos_Debito = [
    "Maestro",
    "Visa Electrón",
    "Mastercard Débito",
    "Cabal 24 hs",
    "Otra..."
]

Tipos_Credito = [
    "American Express",
    "Visa",
    "Mastercard",
    "Credencial",
    "Carta Franca",
    "Cabal",
    "Diners",
    "Tarjeta Shopping",
    "Tarjeta Naranja",
    "Otros..."
]

Tipos_Remito = [
    "Remito R"
]

Decimales_Cantidad = [
    "2 decimales",
    "4 decimales",
    "6 decimales"
]

Decimales_Precio = [
    "2 decimales",
    "4 decimales",
    "6 decimales"
]

Tipos_Tributo = [
   "Impuestos Nacionales",
   "Impuestos Provinciales", 
   "Tributos Municipales",
   "Impuestos Internos",
   "Ingresos Brutos",
   "Percepción de IVA",
   "Percepción de Ingresos Brutos",
   "Percepción por Tributos Municipales",
   "Otras Percepciones",
   "Percepción de IVA a No Categorizado",
   "Otros"
]

# ------------------------------------------------------------------------- #
# Mapeos.
# ------------------------------------------------------------------------- #

Mapeo_Comprobantes = {'Factura C': 2,
                         'Nota de Débito C': 3,
                         'Nota de Crédito C': 4,
                         'Recibo C': 5,
                         'Factura de Crédito Electrónica MiPyMEs (FCE) C': 120,
                         'Nota de Débito Electrónica MiPyMEs (FCE) C': 121,
                         'Nota de Crédito Electrónica MiPyMEs (FCE) C': 122}

Mapeo_Conceptos = {'Productos': 1,
                  'Servicios': 2,
                  'Productos y Servicios': 3}

Mapeo_IVAS = {"IVA Responsable Inscripto": "1",
        "IVA Sujeto Exento": "4",
        "Consumidor Final": "5",
        "Responsable Monotributo": "6",
        "Sujeto No Categorizado": "7",
        "Proveedor del Exterior": "8",
        "Cliente del Exterior": "9",
        "IVA Liberado - Ley Nº 19.640": "10",
        "Monotributista Social": "13",
        "IVA No Alcanzado": "15",
        "Monotributista Trabajador Independiente Promovido": "16"}

Mapeo_Tipos_Pago = {  
   'Contado': '1',
   'Tarjeta de Débito': '2', 
   'Tarjeta de Crédito': '3',
   'Cuenta Corriente': '4',
   'Cheque': '5',
   'Transferencia Bancaria': '6',  
   'Otra': '7',
   'Otros medios de pago electrónico': '8'
}