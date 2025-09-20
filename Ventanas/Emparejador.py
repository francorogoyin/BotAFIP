from Ventanas.Base import *
from Ventanas.Config import *

class Ventana_Emparejador(Ventana_Base):

    """
    Ventana_Emparejador implementa una interfaz de emparejamiento de columnas
    para mapear columnas de archivos a campos de configuración.

    La ventana permite a los usuarios:
        - Emparejar claves de configuración JSON con columnas del DataFrame
        - Importar nombres de columnas desde el DataFrame
        - Guardar mapeos en JSON
        - Acceder a opciones de configuración

    Atributos:
        Ancho (int): El tamaño horizontal de la ventana en píxeles.
        Alto (int): El tamaño vertical de la ventana en píxeles.
        Ruta_Icono (str): Ruta completa al archivo de ícono de la ventana.
        Color_Fondo (str): Código de color hexadecimal para el fondo.
        Ruta_Archivo (str): Ruta al archivo DataFrame para importar columnas.

    Ejemplo:
        Emparejador = Ventana_Emparejador(
            Ancho = 600,
            Alto = 800,
            Ruta_Icono = "Icono.ico",
            Ruta_Archivo = "Datos.xlsx"
        )
        Emparejador.Iniciar()

    """

    def __init__(
        self, 
        Ancho, 
        Alto, 
        Ruta_Icono,
        Ruta_Archivo,
        Color_Fondo = "#f5f5f7"
    ):

        """
        Inicializa una nueva instancia de Ventana_Emparejador.

        Argumentos:
            Ancho (int): El tamaño horizontal de la ventana en píxeles.
            Alto (int): El tamaño vertical de la ventana en píxeles.
            Ruta_Icono (str): Ruta completa al archivo de ícono.
            Ruta_Archivo (str): Ruta al archivo DataFrame.
            Color_Fondo (str): Código de color hexadecimal para el fondo.

        Ejemplo:
            Emparejador = Ventana_Emparejador(
                Ancho = 600,
                Alto = 800,
                Ruta_Icono = "Icono.ico",
                Ruta_Archivo = "Datos.xlsx"
            )

        """

        # Inicializa la ventana padre.
        super().__init__(
            Ancho, 
            Alto, 
            "Emparejamiento", 
            Ruta_Icono, 
            Color_Fondo
        )

        # Almacena propiedades de la instancia.
        self.Ancho = Ancho
        self.Alto = Alto
        self.Ruta_Icono = Ruta_Icono
        self.Ruta_Archivo = Ruta_Archivo

        # Diccionario para almacenar las cajas combinadas.
        self.Cajas_Combinadas = {}
        
        # Carga los emparejamientos JSON.
        self.Cargar_Emparejamientos()
        
        # Configura los estilos modernos.
        self.Configurar_Estilos()
        
        # Crea el contenedor con desplazamiento.
        self.Crear_Contenedor_Principal()
        
        # Crea todas las secciones de emparejamiento.
        self.Crear_Seccion_Autenticacion()
        self.Crear_Seccion_Empresa()
        self.Crear_Seccion_Factura()
        self.Crear_Seccion_Operacion()
        self.Crear_Seccion_Pago()
        self.Crear_Seccion_Producto()
        
        # Crea los botones de control.
        self.Crear_Botones_Control()

    def Configurar_Estilos(self):

        """
        Configura los estilos personalizados para todos los widgets usando 
        un diseño moderno.

        Ejemplo:
            self.Configurar_Estilos()

        """
        
        Estilo = ttk.Style()
        
        # Configura el estilo moderno del marco.
        Estilo.configure(
            "Moderno.TFrame",  # Cambiamos "Modern" por "Moderno"
            background = "#FFFFFF"
        )
        
        # Configura el estilo moderno del marco con etiqueta.
        Estilo.configure(
            "Moderno.TLabelframe",  # Cambiamos "Modern" por "Moderno"
            background = "#FFFFFF",
            foreground = "#1C1C1E",
            font = ("Segoe UI", 11)
        )
        Estilo.configure(
            "Moderno.TLabelframe.Label",  # Cambiamos "Modern" por "Moderno"
            background = "#FFFFFF",
            foreground = "#1C1C1E",
            font = ("Segoe UI", 11, "bold")
        )
        
        # Configura el estilo moderno del botón.
        Estilo.configure(
            "Moderno.TButton",  # Cambiamos "Modern" por "Moderno"
            padding = [15, 8],
            background = "#007AFF",
            font = ("Segoe UI", 10)
        )

    def Crear_Contenedor_Principal(self):

        """
        Crea el contenedor principal con desplazamiento para todas las 
        secciones de emparejamiento.

        Ejemplo:
            self.Crear_Contenedor_Principal()

        """

        # Crea primero un marco contenedor principal.
        self.Marco_Contenedor = ttk.Frame(self.Ventana)
        self.Marco_Contenedor.pack(fill = "both", expand = True)
        
        # Crea el canvas y la barra de desplazamiento.
        self.Lienzo = Tk.Canvas(
            self.Marco_Contenedor,
            background = "#FFFFFF",
            highlightthickness = 0
        )
        self.Barra_Desplazamiento = ttk.Scrollbar(
            self.Marco_Contenedor, 
            orient = "vertical", 
            command = self.Lienzo.yview
        )
        self.Lienzo.configure(
            yscrollcommand = self.Barra_Desplazamiento.set
        )

        # Crea el marco principal.
        self.Marco_Principal = ttk.Frame(
            self.Lienzo,
            style = "Modern.TFrame"
        )
        
        # Configura el desplazamiento.
        self.Barra_Desplazamiento.pack(side = "right", fill = "y")
        self.Lienzo.pack(side = "left", fill = "both", expand = True)
        
        # Crea la ventana en el lienzo.
        self.Lienzo.create_window(
            (0, 0), 
            window = self.Marco_Principal, 
            anchor = "nw",
            width = self.Lienzo.winfo_width()
        )
        
        # Actualiza la región de desplazamiento cuando cambia el tamaño.
        self.Marco_Principal.bind(
            "<Configure>", 
            lambda e: self.Lienzo.configure(
                scrollregion = self.Lienzo.bbox("all")
            )
        )
        self.Lienzo.bind(
            "<Configure>", 
            lambda e: self.Lienzo.itemconfig(
                self.Lienzo.find_withtag("all")[0],
                width = e.width
            )
        )

    def Crear_Marco_Seccion(self, Titulo):

        """
        Crea un marco etiquetado modernizado para una sección de emparejamiento.

        Argumentos:
            Titulo (str): El título de la sección.

        Retorna:
            ttk.LabelFrame: El marco creado.

        Ejemplo:
            Marco = self.Crear_Marco_Seccion("Autenticación")

        """
        
        Marco = ttk.LabelFrame(
            self.Marco_Principal,
            text = Titulo,
            style = "Moderno.TLabelframe",  # Cambiamos "Modern" por "Moderno"
            padding = 15
        )
        Marco.pack(fill = "x", pady = 10, padx = 5)
        return Marco

    def Cargar_Emparejamientos(self):

        """
        Carga los emparejamientos actuales desde el archivo JSON 
        de Equivalencias.

        Ejemplo:
            self.Cargar_Emparejamientos()

        """
        
        try:
            with open(Json_Equivalencias, "r", encoding = "utf-8") as Archivo:
                self.Emparejamientos = json.load(Archivo)
        except FileNotFoundError:
            messagebox.showerror(
                "Error",
                "No se encuentra el archivo Equivalences.json"
            )
            self.Emparejamientos = {}
        except json.JSONDecodeError:
            messagebox.showerror(
                "Error",
                "Error al leer el archivo Equivalences.json"
            )
            self.Emparejamientos = {}

    def Obtener_Columnas_Disponibles(self):

        """
        Obtiene la lista de valores únicos no nulos de los emparejamientos.

        Retorna:
            list: Lista de nombres de columnas disponibles.

        Ejemplo:
            Columnas = self.Obtener_Columnas_Disponibles()

        """
        
        Valores = []
        for Valor in self.Emparejamientos.values():
            if Valor is not None:
                Valores.append(Valor)
        return sorted(list(set(Valores)))

    def Crear_Campo_Emparejamiento(self, Marco, Clave):

        """
        Crea un campo de emparejamiento con etiqueta y caja combinada 
        para una clave dada.

        Argumentos:
            Marco (ttk.Frame): Marco padre donde agregar el campo.
            Clave (str): Clave JSON para crear el emparejamiento.

        Ejemplo:
            self.Crear_Campo_Emparejamiento(Marco, "Usuario_AFIP")

        """
        
        Marco_Campo = ttk.Frame(Marco)
        Marco_Campo.pack(fill = "x", pady = 5)
        
        ttk.Label(
            Marco_Campo, 
            text = Clave + ":"
        ).pack(side = "left", padx = 5)
        
        Caja_Combinada = ttk.Combobox(Marco_Campo)

        Caja_Combinada.pack(
            side = "right", 
            fill = "x", 
            expand = True, 
            padx = 5
        )
        
        # Establece el valor actual si existe.
        if self.Emparejamientos.get(Clave):
            Caja_Combinada.set(self.Emparejamientos[Clave])
            
        # Almacena la referencia.
        self.Cajas_Combinadas[Clave] = Caja_Combinada

    def Crear_Seccion_Autenticacion(self):

        """
        Crea la sección de emparejamiento para autenticación AFIP.

        Ejemplo:
            self.Crear_Seccion_Autenticacion()

        """
        
        Marco = self.Crear_Marco_Seccion("Autenticación AFIP")
        
        for Clave in ["Usuario_AFIP", "Contrasena_AFIP"]:
            self.Crear_Campo_Emparejamiento(Marco, Clave)

    def Crear_Seccion_Empresa(self):

        """
        Crea la sección de emparejamiento para información de empresa.

        Ejemplo:
            self.Crear_Seccion_Empresa()

        """
        
        Marco = self.Crear_Marco_Seccion("Información de Empresa")
        
        for Clave in ["Empresa"]:
            self.Crear_Campo_Emparejamiento(Marco, Clave)

    def Crear_Seccion_Factura(self):

        """
        Crea la sección de emparejamiento para configuración de facturación.

        Ejemplo:
            self.Crear_Seccion_Factura()

        """
        
        Marco = self.Crear_Marco_Seccion("Configuración de Facturación")
        
        Claves = [
            "Punto_Venta",
            "Comprobante",
            "Fecha",
            "Concepto",
            "Moneda_Extranjera",
            "Tipo_Cambio",
            "Actividad_Asociada",
            "Referencia"
        ]
        
        for Clave in Claves:
            self.Crear_Campo_Emparejamiento(Marco, Clave)

    def Crear_Seccion_Operacion(self):

        """
        Crea la sección de emparejamiento para detalles de operación.

        Ejemplo:
            self.Crear_Seccion_Operacion()

        """
        
        Marco = self.Crear_Marco_Seccion("Datos de Operación")
        
        Claves = [
            "IVA",
            "Tipo_DNI",
            "Numero_DNI",
            "Apellido_Nombre_Razon_Social",
            "Domicilio_Comercial",
            "Correo_Electronico",
            "Mas_Un_Comprador"
        ]
        
        for Clave in Claves:
            self.Crear_Campo_Emparejamiento(Marco, Clave)

    def Crear_Seccion_Pago(self):

        """
        Crea la sección de emparejamiento para métodos de pago.

        Ejemplo:
            self.Crear_Seccion_Pago()

        """
        
        Marco = self.Crear_Marco_Seccion("Métodos de Pago")
        
        Claves = ["Tipo_Pago", "Tipo_Debito", "Numero_Debito", "Tipo_Credito", "Numero_Credito", "Remitos"]
        
        for Clave in Claves:
            self.Crear_Campo_Emparejamiento(Marco, Clave)

    def Crear_Seccion_Producto(self):

        """
        Crea la sección de emparejamiento para información del producto.

        Ejemplo:
            self.Crear_Seccion_Producto()

        """
        
        Marco = self.Crear_Marco_Seccion("Información del Producto")
        
        Claves = [
            "Codigo",
            "Producto",
            "Cantidad",
            "Unidad_Medida",
            "Precio_Unitario",
            "Bonificacion_Porcentual",
            "Decimales_Precio",
            "Decimales_Cantidad"
        ]
        
        for Clave in Claves:
            self.Crear_Campo_Emparejamiento(Marco, Clave)

    def Crear_Botones_Control(self):
        
        """
        Crea la sección de botones de control con botones de Importar, 
        Guardar y Configuración.

        Ejemplo:
            self.Crear_Botones_Control()

        """
        
        # Crea el marco de botones.
        self.Marco_Botones = ttk.Frame(
            self.Ventana, 
            style = "Moderno.TFrame",
            padding = (10, 5, 10, 10)
        )
        self.Marco_Botones.pack(
            fill = "x", 
            side = "bottom"
        )

        # Crea el contenedor de botones para centrado.
        Contenedor_Botones = ttk.Frame(
            self.Marco_Botones,
            style = "Moderno.TFrame"
        )
        Contenedor_Botones.pack(anchor = "center")

        # Botón de importar.
        self.Boton_Importar = ttk.Button(
            Contenedor_Botones, 
            text = "Importar", 
            command = self.Importar_Columnas,
            style = "Moderno.TButton",
            padding = (20, 10)
        )
        self.Boton_Importar.pack(
            side = "left", 
            padx = 10
        )

        # Botón de guardar.
        self.Boton_Guardar = ttk.Button(
            Contenedor_Botones, 
            text = "Guardar", 
            command = self.Guardar_Emparejamientos,
            style = "Moderno.TButton",
            padding = (20, 10)
        )
        self.Boton_Guardar.pack(
            side = "left", 
            padx = 10
        )

        # Botón de configuración.
        self.Boton_Config = ttk.Button(
            Contenedor_Botones, 
            text = "Configuración", 
            command = self.Abrir_Ventana_Configuracion,
            style = "Moderno.TButton",
            padding = (20, 10)
        )
        self.Boton_Config.pack(
            side = "left", 
            padx = 10
        )

    def Importar_Columnas(self):

        """
        Importa nombres de columnas desde el DataFrame y actualiza las 
        cajas combinadas.

        Ejemplo:
            self.Importar_Columnas()

        """
        
        try:
            # Lee el DataFrame.
            if self.Ruta_Archivo.endswith('.csv'):
                DataFrame = pd.read_csv(self.Ruta_Archivo)
            else:
                DataFrame = pd.read_excel(self.Ruta_Archivo)
            
            # Obtiene nombres de columnas.
            Columnas = list(DataFrame.columns)
            
            # Limpia todos los emparejamientos.
            for Clave in self.Emparejamientos:
                self.Emparejamientos[Clave] = None
                
            # Actualiza las cajas combinadas.
            for Clave in self.Emparejamientos.keys():
                if Clave in self.Cajas_Combinadas:
                    try:
                        Caja_Combinada = self.Cajas_Combinadas[Clave]
                        Caja_Combinada.set("")  
                        Caja_Combinada["values"] = Columnas  
                    except Exception as Error:
                        print(
                            f"Error actualizando caja combinada {Clave}: " + 
                            f"{str(Error)}"
                        ) 
                        continue
            
            messagebox.showinfo(
                "Éxito",
                "Columnas importadas correctamente."
            )
            
        except Exception as Error:
            messagebox.showerror(
                "Error",
                f"Error al importar columnas: {str(Error)}"
            )

            self.Ventana.destroy()

    def Guardar_Emparejamientos(self):

        """
        Guarda los emparejamientos actuales en el archivo JSON.

        Ejemplo:
            self.Guardar_Emparejamientos()

        """

        try:
            # Actualiza emparejamientos desde cajas combinadas.
            for Clave, Caja_Combinada in self.Cajas_Combinadas.items():
                Valor = Caja_Combinada.get()
                self.Emparejamientos[Clave] = Valor if Valor else None
                
            # Guarda en JSON.
            with open(Json_Equivalencias, "w", encoding = "utf-8") as Archivo:
                json.dump(
                    self.Emparejamientos, 
                    Archivo, 
                    indent = 4, 
                    ensure_ascii = False
                )
                
            messagebox.showinfo(
                "Éxito",
                "Mapeo guardado correctamente."
            )
            
        except Exception as Error:
            messagebox.showerror(
                "Error",
                f"Error al guardar el mapeo: {str(Error)}"
            )
        
        # Destruye la ventana actual.
        self.Ventana.destroy()

    def Abrir_Ventana_Configuracion(self):

        """
        Abre la ventana de configuración.

        Ejemplo:
            self.Abrir_Ventana_Configuracion()

        """
        
        # Destruye la ventana actual.
        self.Ventana.destroy()

        try:
            Configuracion = Ventana_Configuracion(
                Ancho = self.Ancho,
                Alto = self.Alto,
                Ruta_Icono = self.Ruta_Icono
            )
            Configuracion.Iniciar()
            
        except Exception as Error:
            messagebox.showerror(
                "Error",
                f"Error al abrir la configuración: {str(Error)}"
            )

    def Iniciar(self):

        """
        Inicializa y ejecuta el bucle principal de la ventana de 
        emparejamiento.

        Ejemplo:
            self.Iniciar()  # Inicia la ventana de emparejamiento.

        """
        
        self.Ventana.mainloop()