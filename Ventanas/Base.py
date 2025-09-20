import tkinter as Tk
from tkinter import ttk, filedialog, messagebox, TclError
from Globales import *
from Validacion import *
import json
from typing import Optional, Tuple, Dict, Any
from datetime import datetime, timedelta
import webbrowser
import hashlib
import pandas as pd

class Ventana_Base:
    
    """
    Clase reutilizable para crear una ventana básica.

    Attributes:
        Ancho (int): El ancho de la ventana.
        Alto (int): El alto de la ventana.
        Titulo (str): El título de la ventana.
        Ruta_Icono (str): Ruta al archivo de ícono de la ventana.
        Color_Fondo (str): Color de fondo de la ventana.

    Example:
        Ventana_Base = Ventana_Base(
            800, 
            600, 
            "Aplicacion", 
            "icono.ico"
        )
        Ventana_Base.Ventana.mainloop()

    """

    def __init__(
        self, 
        Ancho, 
        Alto, 
        Titulo, 
        Ruta_Icono, 
        Color_Fondo = "#e3d1cd"
    ):
    
        """
        Inicializa una nueva instancia de Ventana_Base.

        Args:
            Ancho (int): Ancho de la ventana en píxeles.
            Alto (int): Alto de la ventana en píxeles.
            Titulo (str): Título que se mostrará en la barra de la ventana.
            Ruta_Icono (str): Ruta al archivo de ícono.
            Color_Fondo (str): Color de fondo en formato hexadecimal.

        """

        self.Ventana = Tk.Tk()
        self.Ventana.title(Titulo)
        self.Ventana.geometry(f"{Ancho}x{Alto}")
        self.Ventana.configure(bg = Color_Fondo)

        # Configurar ícono de la ventana.
        self.Ventana.iconbitmap(Ruta_Icono)

        # Configurar estilos de los elementos.
        self.Estilo = ttk.Style()
        self.Estilo.configure(
            "Custom.TFrame", 
            background = Color_Fondo
        )
        self.Estilo.configure(
            "TButton", 
            font = ("Calibri Light", 14)
        )
        self.Estilo.configure(
            "TLabel", 
            font = ("Calibri Light", 14)
        )
        self.Estilo.configure(
            "TEntry", 
            font = ("Calibri Light", 12)
        )