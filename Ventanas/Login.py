from Ventanas.Base import *
from Ventanas.BotAFIP import *

class Ventana_Login(Ventana_Base):

    """
    Ventana_Login implementa una interfaz moderna de inicio de sesión para 
    la aplicación BotAFIP con autenticación de usuario y recuperación de 
    contraseña.

    Atributos:
        Ancho (int): El tamaño horizontal de la ventana en píxeles.
        Alto (int): El tamaño vertical de la ventana en píxeles.
        Ruta_Icono (str): Ruta completa al archivo de ícono.
        Color_Fondo (str): Código de color hexadecimal para el fondo.
        Ruta_Archivo_Usuarios (str): Ruta al archivo Excel con datos.
        Colores_Tema (Dict[str, str]): Esquema de colores para interfaz.
        Ventana (Tk.Window): La ventana principal de la aplicación.
        Marco_Contenido (ttk.Frame): Contenedor principal elementos UI.

    Ejemplo:
        Login = Ventana_Login(
            Ancho = 400,
            Alto = 500,
            Ruta_Icono = "Logo.ico"
        )
        Login.Iniciar()

    """

    def __init__(
        self, 
        Ancho: int = 450, 
        Alto: int = 550, 
        Ruta_Icono: str = Ruta_Icono, 
        Color_Fondo: str = "#f5f5f7",
        Ruta_Archivo_Usuarios: str = Base_Datos_Usuarios
    ):

        # Inicializa la clase padre.
        super().__init__(
            Ancho, 
            Alto, 
            "Login - BotAFIP", 
            Ruta_Icono, 
            Color_Fondo
        )
        self.Ventana.resizable(False, False)
        
        # Configura el ícono de la ventana.
        try:
            self.Ventana.iconbitmap(Ruta_Icono)
        except Exception:
            pass  # El ícono es opcional.
        
        # Define colores del tema para estilo consistente.
        self.Colores_Tema: Dict[str, str] = {
            "Primario": "#007AFF",
            "Secundario": "#5856D6",
            "Exito": "#34C759",
            "Fondo": Color_Fondo,
            "Superficie": "#FFFFFF",
            "Texto": "#1C1C1E",
            "Texto_Secundario": "#8E8E93"
        }
        
        # Almacena parámetros de inicialización.
        self.Ancho: int = Ancho
        self.Alto: int = Alto
        self.Ruta_Icono: str = Ruta_Icono
        self.Ruta_Archivo_Usuarios: str = Ruta_Archivo_Usuarios
        
        # Configura el estilo moderno.
        self.Configurar_Estilos()
        
        # Crea el contenedor principal para diseño responsivo.
        self.Crear_Contenedor_Principal()
        
        # Inicializa componentes de la interfaz.
        self.Crear_Seccion_Logo()
        self.Crear_Formulario_Login()
        
        # Centra la ventana en la pantalla.
        self.Centrar_Ventana()

    def Configurar_Estilos(self):

        """
        Configura estilos personalizados para todos los widgets usando un 
        lenguaje de diseño moderno.

        Ejemplo:
            self.Configurar_Estilos()  # Aplica el estilo moderno.

        """

        Estilo = ttk.Style()
        
        # Configura el estilo moderno de entrada.
        Estilo.configure(
            "Modern.TEntry",
            padding = 10,
            fieldbackground = self.Colores_Tema["Superficie"]
        )
        
        # Configura el estilo moderno del botón.
        Estilo.configure(
            "Modern.TButton",
            padding = (20, 10),
            font = ("Segoe UI", 11),
            background = self.Colores_Tema["Primario"]
        )
        
        # Configura el estilo del marco.
        Estilo.configure(
            "Modern.TFrame",
            background = self.Colores_Tema["Fondo"]
        )
        
        # Configura el estilo de casilla de verificación.
        Estilo.configure(
            "Modern.TCheckbutton",
            background = self.Colores_Tema["Fondo"],
            font = ("Segoe UI", 10)
        )

    def Crear_Contenedor_Principal(self):

        """
        Crea el marco contenedor principal con diseño de cuadrícula 
        responsiva.

        Ejemplo:
            self.Crear_Contenedor_Principal()  # Configura diseño principal.

        """

        self.Marco_Contenido = ttk.Frame(
            self.Ventana,
            style = "Modern.TFrame",
            padding = 20
        )
        self.Marco_Contenido.grid(
            row = 0,
            column = 0,
            sticky = "nsew"
        )
        
        # Configura pesos de cuadrícula para responsividad.
        self.Ventana.grid_rowconfigure(0, weight = 1)
        self.Ventana.grid_columnconfigure(0, weight = 1)
        
        # Configura cuadrícula del marco de contenido.
        for Indice in range(3):
            self.Marco_Contenido.grid_rowconfigure(Indice, weight = 1)
        self.Marco_Contenido.grid_columnconfigure(0, weight = 1)

    def Crear_Seccion_Logo(self):

        """
        Crea la sección del logo en la parte superior de la ventana.

        Ejemplo:
            self.Crear_Seccion_Logo()  # Configura visualización del logo.

        """

        Marco_Logo = ttk.Frame(
            self.Marco_Contenido,
            style = "Modern.TFrame"
        )
        Marco_Logo.grid(
            row = 0,
            column = 0,
            sticky = "n",
            pady = (0, 20)
        )
        
        # Crea etiqueta del logo con tamaño apropiado.
        self.Imagen_Logo = Tk.PhotoImage(file = Ruta_Banner)
        self.Imagen_Logo = self.Imagen_Logo.subsample(3, 3)
        Etiqueta_Logo = Tk.Label(
            Marco_Logo,
            image = self.Imagen_Logo,
            bg = self.Colores_Tema["Fondo"]
        )
        Etiqueta_Logo.pack()

    def Crear_Formulario_Login(self):

        """
        Crea el formulario de inicio de sesión con campos de usuario, 
        contraseña y botones.

        Ejemplo:
            self.Crear_Formulario_Login()  # Configura interfaz de login.

        """

        Marco_Formulario = ttk.Frame(
            self.Marco_Contenido,
            style = "Modern.TFrame"
        )
        Marco_Formulario.grid(
            row = 1,
            column = 0,
            sticky = "n",
            pady = 20
        )
        
        # Entrada de usuario.
        self.Entrada_Usuario = ttk.Entry(
            Marco_Formulario,
            style = "Modern.TEntry",
            font = ("Segoe UI", 11),
            width = 30
        )
        self.Agregar_Placeholder(
            self.Entrada_Usuario,
            "Usuario o correo",
            self.Colores_Tema["Texto_Secundario"]
        )
        self.Entrada_Usuario.pack(pady = (0, 10))
        
        # Entrada de contraseña.
        self.Entrada_Contrasena = ttk.Entry(
            Marco_Formulario,
            style = "Modern.TEntry",
            font = ("Segoe UI", 11),
            width = 30,
            show = "•"
        )
        self.Agregar_Placeholder(
            self.Entrada_Contrasena,
            "Contraseña",
            self.Colores_Tema["Texto_Secundario"]
        )
        self.Entrada_Contrasena.pack(pady = (0, 10))
        
        # Casilla de recordar usuario.
        self.Variable_Recordar = Tk.BooleanVar()
        Casilla_Recordar = ttk.Checkbutton(
            Marco_Formulario,
            text = "Recordarme",
            style = "Modern.TCheckbutton",
            variable = self.Variable_Recordar
        )
        Casilla_Recordar.pack(pady = (0, 10))
        
        # Botón de inicio de sesión.
        Boton_Login = ttk.Button(
            Marco_Formulario,
            text = "Iniciar Sesión",
            style = "Modern.TButton",
            command = self.Validar_Login
        )
        Boton_Login.pack(pady = (0, 10))
        
        # Marco de botones de recuperación.
        Marco_Recuperacion = ttk.Frame(
            Marco_Formulario,
            style = "Modern.TFrame"
        )
        Marco_Recuperacion.pack(pady = (0, 5))
        
        # Botón de olvidé contraseña.
        Boton_Olvide_Contrasena = Tk.Button(
            Marco_Recuperacion,
            text = "¿Olvidaste tu contraseña?",
            fg = self.Colores_Tema["Primario"],
            bg = self.Colores_Tema["Fondo"],
            bd = 0,
            cursor = "hand2",
            command = lambda: webbrowser.open(Enlace_Recuperacion)
        )
        Boton_Olvide_Contrasena.pack()
        
        # Botón de olvidé usuario.
        Boton_Olvide_Usuario = Tk.Button(
            Marco_Recuperacion,
            text = "¿Olvidaste tu usuario?",
            fg = self.Colores_Tema["Primario"],
            bg = self.Colores_Tema["Fondo"],
            bd = 0,
            cursor = "hand2",
            command = lambda: webbrowser.open(Enlace_Recuperacion)
        )
        Boton_Olvide_Usuario.pack()

    def Encriptar_Contrasena(self, Contrasena: str) -> str:

        """
        Crea un hash SHA-256 de la contraseña proporcionada.

        Argumentos:
            Contrasena (str): La contraseña a encriptar.

        Retorna:
            str: La contraseña encriptada.

        Ejemplo:
            Encriptada = self.Encriptar_Contrasena("micontrasena123")

        """

        return hashlib.sha256(Contrasena.encode()).hexdigest()

    def Validar_Login(self):

        """
        Valida las credenciales del usuario y gestiona los intentos de 
        inicio de sesión.

        Ejemplo:
            self.Validar_Login()  # Valida intento de inicio de sesión.

        """

        Usuario = self.Entrada_Usuario.get()
        Contrasena = self.Entrada_Contrasena.get()
        
        try:
            DataFrame_Usuarios = pd.read_excel(self.Ruta_Archivo_Usuarios)
            
            # Verifica si es email o usuario.
            Fila_Usuario = DataFrame_Usuarios.loc[
                (DataFrame_Usuarios["Usuario"] == Usuario) | 
                (DataFrame_Usuarios["Email"] == Usuario)
            ]
            
            if Fila_Usuario.empty:
                messagebox.showerror(
                    "Error",
                    "Usuario o contraseña inválidos."
                )
                return
            
            Datos_Usuario = Fila_Usuario.iloc[0]
            
            # Verifica si la cuenta está bloqueada.
            if Datos_Usuario["Is_Blocked"]:
                Ultimo_Fallo = pd.to_datetime(
                    Datos_Usuario["Last_Failed_Attempt"]
                )
                Duracion_Bloqueo = timedelta(hours = 8)
                
                if datetime.now() - Ultimo_Fallo < Duracion_Bloqueo:
                    messagebox.showerror(
                        "Error",
                        "Cuenta bloqueada. Por favor, reinicia la " + 
                        "contraseña."
                    )
                    return
                else:
                    # Desbloquea la cuenta después de 8 horas.
                    DataFrame_Usuarios.loc[
                        DataFrame_Usuarios["Usuario"] == Usuario,
                        ["Is_Blocked", "Failed_Attempts"]
                    ] = [False, 0]
            
            # Valida la contraseña.
            if (Datos_Usuario["Password"] == 
                self.Encriptar_Contrasena(Contrasena)):
                # Reinicia intentos fallidos al tener éxito.
                DataFrame_Usuarios.loc[
                    DataFrame_Usuarios["Usuario"] == Usuario,
                    "Failed_Attempts"
                ] = 0
                
                # Actualiza estado de recordar usuario.
                DataFrame_Usuarios.loc[
                    DataFrame_Usuarios["Usuario"] == Usuario,
                    "Remember_Me"
                ] = self.Variable_Recordar.get()
                
                # Guarda cambios.
                DataFrame_Usuarios.to_excel(
                    self.Ruta_Archivo_Usuarios,
                    index = False
                )
                
                # Abre ventana principal y cierra login.
                self.Abrir_Ventana_Principal()
            else:
                # Incrementa intentos fallidos.
                Intentos_Fallidos = Datos_Usuario["Failed_Attempts"] + 1
                DataFrame_Usuarios.loc[
                    DataFrame_Usuarios["Usuario"] == Usuario,
                    "Failed_Attempts"
                ] = Intentos_Fallidos
                
                # Bloquea cuenta después de 10 intentos fallidos.
                if Intentos_Fallidos >= 10:
                    DataFrame_Usuarios.loc[
                        DataFrame_Usuarios["Usuario"] == Usuario,
                        ["Is_Blocked", "Last_Failed_Attempt"]
                    ] = [True, datetime.now()]
                    messagebox.showerror(
                        "Error",
                        "Demasiados intentos fallidos. La cuenta fue " + 
                        "bloqueada. Por favor, reinicia la contraseña."
                    )
                else:
                    messagebox.showerror(
                        "Error",
                        "Usuario o contraseña inválidos."
                    )
                
                # Guarda cambios.
                DataFrame_Usuarios.to_excel(
                    self.Ruta_Archivo_Usuarios,
                    index = False
                )
        
        except Exception as Error:
            messagebox.showerror(
                "Error",
                f"Error en el inicio de sesión: {str(Error)}"
            )

    def Agregar_Placeholder(
        self,
        Entrada: ttk.Entry,
        Texto_Placeholder: str,
        Color: str
    ):

        """
        Configura un widget Entry con texto placeholder y estilo moderno.

        Argumentos:
            Entrada (ttk.Entry): El widget a agregar placeholder.
            Texto_Placeholder (str): El texto a mostrar cuando esté vacío.
            Color (str): El color para el texto placeholder.

        Ejemplo:
            self.Agregar_Placeholder(
                Entrada_Usuario,
                "Usuario",
                Colores_Tema["Texto_Secundario"]
            )

        """

        def Al_Enfocar(Evento: Optional[Tk.Event]) -> None:
            if Entrada.get() == Texto_Placeholder:
                Entrada.delete(0, Tk.END)
                if isinstance(Entrada, ttk.Entry):
                    Entrada.config(
                        foreground = self.Colores_Tema["Texto"]
                    )
                    if Texto_Placeholder == "Contraseña":
                        Entrada.config(show = "•")

        def Al_Desenfocar(Evento: Optional[Tk.Event]) -> None:
            if not Entrada.get():
                Entrada.insert(0, Texto_Placeholder)
                if isinstance(Entrada, ttk.Entry):
                    Entrada.config(
                        foreground = Color,
                        show = ""
                    )
        
        Entrada.insert(0, Texto_Placeholder)
        Entrada.config(foreground = Color)
        Entrada.bind("<FocusIn>", Al_Enfocar)
        Entrada.bind("<FocusOut>", Al_Desenfocar)

    def Abrir_Ventana_Principal(self):

        """
        Abre la ventana principal de BotAFIP después de un inicio de sesión 
        exitoso.

        Ejemplo:
            self.Abrir_Ventana_Principal()  # Abre ventana principal.

        """
        
        self.Ventana.quit()  # Detiene el bucle principal actual.
        self.Ventana.destroy()  # Destruye ventana de login.
        
        # Crea nueva ventana después de destruir la anterior.
        Nueva_Ventana = Ventana_BotAFIP(
            Ancho = 800,
            Alto = 500,
            Ruta_Icono = self.Ruta_Icono
        )
        Nueva_Ventana.Iniciar()

    def Centrar_Ventana(self):

        """
        Centra la ventana de login en la pantalla.

        Ejemplo:
            self.Centrar_Ventana()  # Centra la ventana en pantalla.

        """

        # Obtiene dimensiones de la pantalla.
        Ancho_Pantalla = self.Ventana.winfo_screenwidth()
        Alto_Pantalla = self.Ventana.winfo_screenheight()
        
        # Calcula posición.
        Posicion_X = (Ancho_Pantalla - self.Ancho) // 2
        Posicion_Y = (Alto_Pantalla - self.Alto) // 2
        
        # Establece posición de la ventana.
        self.Ventana.geometry(
            f"{self.Ancho}x{self.Alto}+{Posicion_X}+{Posicion_Y}"
        )

    def Verificar_Usuario_Recordado(self) -> bool:

        """
        Verifica si hay un usuario recordado e inicia sesión 
        automáticamente.

        Retorna:
            bool: True si se encontró y se inició sesión con un usuario 
            recordado, False en caso contrario.

        Ejemplo:
            Esta_Recordado = self.Verificar_Usuario_Recordado()

        """

        try:
            DataFrame_Usuarios = pd.read_excel(self.Ruta_Archivo_Usuarios)
            Usuario_Recordado = DataFrame_Usuarios.loc[
                (DataFrame_Usuarios["Remember_Me"] == True) & 
                (DataFrame_Usuarios["Is_Blocked"] == False)
            ]
            
            if not Usuario_Recordado.empty:
                # Verifica si el usuario existe y no está bloqueado.
                Datos_Usuario = Usuario_Recordado.iloc[0]
                if not Datos_Usuario["Is_Blocked"]:
                    return True
            
            return False
        
        except Exception:
            return False

    def Iniciar(self) -> None:
        
        """
        Inicializa la ventana de login y verifica usuarios recordados.

        Ejemplo:
            self.Iniciar()  # Inicia la aplicación de login.

        """

        self.Ventana.mainloop()