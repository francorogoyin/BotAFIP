import tkinter as Tk
from tkinter import ttk
from typing import Optional, Callable, Any, Dict
import asyncio
from Errors import Validation_Error

class Custom_Entry(ttk.Entry):

    """
    Enhanced Entry widget with placeholder and validation support.

    Attributes:
        Placeholder_Text (str): Text to show when entry is empty.
        Placeholder_Color (str): Color for placeholder text.
        Normal_Color (str): Color for normal text.
        Validation_Function (Callable): Function to validate input.
    
    """

    def __init__(
        self,
        Parent: Any,
        Placeholder_Text: str = "",
        Placeholder_Color: str = "gray",
        Normal_Color: str = "black",
        Validation_Function: Optional[Callable] = None,
        **kwargs
    ):
        super().__init__(Parent, **kwargs)
        
        self.Placeholder_Text = Placeholder_Text
        self.Placeholder_Color = Placeholder_Color
        self.Normal_Color = Normal_Color
        self.Validation_Function = Validation_Function
        
        self.bind("<FocusIn>", self._On_Focus_In)
        self.bind("<FocusOut>", self._On_Focus_Out)
        
        self._Show_Placeholder()

    def _Show_Placeholder(self) -> None:

        """
        Shows the placeholder text if the entry is empty.
        
        """
        
        if not self.get():
            self.insert(0, self.Placeholder_Text)
            self.config(foreground=self.Placeholder_Color)

    def _On_Focus_In(self, Event: Optional[Tk.Event]) -> None:

        """
        Handles focus in event by clearing placeholder.

        Args:
            Event (Optional[Tk.Event]): The focus event.
        
        """
        
        if self.get() == self.Placeholder_Text:
            self.delete(0, Tk.END)
            self.config(foreground=self.Normal_Color)

    def _On_Focus_Out(self, Event: Optional[Tk.Event]) -> None:

        """
        Handles focus out event by showing placeholder if empty.

        Args:
            Event (Optional[Tk.Event]): The focus event.
        
        """
        
        if not self.get():
            self._Show_Placeholder()

    def Get_Value(self) -> str:

        """
        Gets the current value, excluding placeholder.

        Returns:
            str: The current entry value.
        
        """
        
        Value = self.get()
        if Value == self.Placeholder_Text:
            return ""
        return Value

    def Set_Value(self, Value: str) -> None:

        """
        Sets the entry value, handling placeholder.

        Args:
            Value (str): The value to set.
        
        """
        
        self.delete(0, Tk.END)
        if Value:
            self.insert(0, Value)
            self.config(foreground=self.Normal_Color)
        else:
            self._Show_Placeholder()

class Validated_Entry(Custom_Entry):

    """
    Entry widget with built-in validation support.

    This widget extends Custom_Entry to add real-time input validation.

    Attributes:
        Error_Color (str): Color to use for invalid input.
        Error_Text (str): Text to show when validation fails.
    
    """

    def __init__(
        self,
        Parent: Any,
        Error_Color: str = "red",
        Error_Text: str = "Invalid input",
        **kwargs
    ):
        super().__init__(Parent, **kwargs)
        
        self.Error_Color = Error_Color
        self.Error_Text = Error_Text
        
        self.Error_Label = ttk.Label(
            Parent,
            text="",
            foreground=Error_Color
        )
        
        self.bind("<KeyRelease>", self._Validate_Input)

    def _Validate_Input(self, Event: Optional[Tk.Event]) -> None:

        """
        Validates input when the user types.

        Args:
            Event (Optional[Tk.Event]): The key event.
        
        """
        
        if self.Validation_Function:
            Value = self.Get_Value()
            try:
                Is_Valid = self.Validation_Function(Value)
                if Is_Valid:
                    self.Error_Label.config(text="")
                else:
                    self.Error_Label.config(text=self.Error_Text)
            except Validation_Error as Error:
                self.Error_Label.config(text=str(Error))

    def Pack(self, **kwargs) -> None:

        """
        Packs the entry and its error label.

        Args:
            **kwargs: Pack options.
        
        """
        
        super().pack(**kwargs)
        self.Error_Label.pack(pady=(0, 5))

class Loading_Button(ttk.Button):

    """
    Button that shows loading state during async operations.

    This button automatically disables and shows loading text while 
    processing.

    Attributes:
        Original_Text (str): Normal button text.
        Loading_Text (str): Text to show while loading.
    
    """

    def __init__(
        self,
        Parent: Any,
        Loading_Text: str = "Processing...",
        **kwargs
    ):
        self.Original_Text = kwargs.get("text", "")
        self.Loading_Text = Loading_Text
        super().__init__(Parent, **kwargs)

    async def Click_Handler(
        self, 
        Callback: Callable,
        *args, 
        **kwargs
    ) -> None:
        
        """
        Handles button click with loading state.

        Args:
            Callback (Callable): The function to call.
            *args: Positional arguments for callback.
            **kwargs: Keyword arguments for callback.
        
        """
        
        self.config(state="disabled", text=self.Loading_Text)
        try:
            if asyncio.iscoroutinefunction(Callback):
                await Callback(*args, **kwargs)
            else:
                await asyncio.get_event_loop().run_in_executor(
                    None,
                    lambda: Callback(*args, **kwargs)
                )
        finally:
            self.config(state="normal", text=self.Original_Text)

class Form_Section(ttk.LabelFrame):

    """
    Reusable form section with consistent styling.

    This widget provides a standard way to group form elements.

    Attributes:
        Style (str): TTK style to use.
        Padding (int): Internal padding.
    
    """

    def __init__(
        self,
        Parent: Any,
        Title: str,
        Style: str = "Modern.TLabelframe",
        Padding: int = 15,
        **kwargs
    ):
        super().__init__(
            Parent,
            text=Title,
            style=Style,
            padding=Padding,
            **kwargs
        )
        
        self.columnconfigure(0, weight=1)

    def Add_Field(
        self,
        Label_Text: str,
        Widget_Class: Any,
        **Widget_Options
    ) -> Any:
        
        """
        Adds a labeled field to the form section.

        Args:
            Label_Text (str): Text for the field label.
            Widget_Class (Any): Widget class to instantiate.
            **Widget_Options: Options for the widget.

        Returns:
            Any: The created widget instance.

        Example:
            Entry = Form_Section.Add_Field("Name:", Custom_Entry)
        
        """
        
        Frame = ttk.Frame(self)
        Frame.grid(sticky="ew", pady=5, padx=5)
        Frame.columnconfigure(1, weight=1)
        
        Label = ttk.Label(Frame, text=Label_Text)
        Label.grid(row=0, column=0, sticky="w", padx=(0, 10))
        
        Widget = Widget_Class(Frame, **Widget_Options)
        Widget.grid(row=0, column=1, sticky="ew")
        
        return Widget

class Scrolled_Frame(ttk.Frame):
    
    """
    Frame with automatic scrolling support.

    This widget adds scrollbars when content exceeds frame size.

    Attributes:
        Canvas (Tk.Canvas): The canvas used for scrolling.
        Scrollbar (ttk.Scrollbar): The vertical scrollbar.
        Inner_Frame (ttk.Frame): The frame containing widgets.

    """

    def __init__(
        self,
        Parent: Any,
        **kwargs
    ):
        super().__init__(Parent, **kwargs)
        
        # Create canvas with scrollbar
        self.Canvas = Tk.Canvas(
            self,
            highlightthickness=0
        )
        self.Scrollbar = ttk.Scrollbar(
            self,
            orient="vertical",
            command=self.Canvas.yview
        )
        self.Inner_Frame = ttk.Frame(self.Canvas)
        
        # Configure scrolling
        self.Canvas.configure(
            yscrollcommand=self.Scrollbar.set
        )
        
        # Pack elements
        self.Scrollbar.pack(side="right", fill="y")
        self.Canvas.pack(side="left", fill="both", expand=True)
        
        # Create window in canvas
        self._Window_ID = self.Canvas.create_window(
            (0, 0),
            window=self.Inner_Frame,
            anchor="nw"
        )
        
        # Bind events
        self.Inner_Frame.bind(
            "<Configure>",
            self._On_Frame_Configure
        )
        self.Canvas.bind(
            "<Configure>",
            self._On_Canvas_Configure
        )
        
        # Bind mouse wheel
        self.Canvas.bind_all(
            "<MouseWheel>",
            self._On_Mouse_Wheel
        )

    def _On_Frame_Configure(
        self, 
        Event: Optional[Tk.Event]
    ) -> None:
        
        """
        Handles frame resize events.

        Args:
            Event (Optional[Tk.Event]): The configure event.
        
        """
        
        self.Canvas.configure(
            scrollregion=self.Canvas.bbox("all")
        )

    def _On_Canvas_Configure(
        self, 
        Event: Optional[Tk.Event]
    ) -> None:
        
        """
        Handles canvas resize events.

        Args:
            Event (Optional[Tk.Event]): The configure event.
        
        """
        
        # Update inner frame width to match canvas
        self.Canvas.itemconfig(
            self._Window_ID,
            width=Event.width if Event else self.Canvas.winfo_width()
        )

    def _On_Mouse_Wheel(
        self, 
        Event: Optional[Tk.Event]
    ) -> None:
        
        """
        Handles mouse wheel scrolling.

        Args:
            Event (Optional[Tk.Event]): The mouse wheel event.
        
        """
        
        if Event:
            self.Canvas.yview_scroll(
                int(-1 * (Event.delta / 120)),
                "units"
            )

class Progress_Frame(ttk.Frame):

    """
    Frame showing progress with status text and bar.

    This widget provides visual feedback for long operations.

    Attributes:
        Progress_Bar (ttk.Progressbar): The progress indicator.
        Status_Label (ttk.Label): Label showing current status.

    """

    def __init__(
        self,
        Parent: Any,
        **kwargs
    ):
        super().__init__(Parent, **kwargs)
        
        # Create status label
        self.Status_Label = ttk.Label(
            self,
            text="Ready"
        )
        self.Status_Label.pack(pady=(0, 5))
        
        # Create progress bar
        self.Progress_Bar = ttk.Progressbar(
            self,
            mode="determinate",
            length=300
        )
        self.Progress_Bar.pack(fill="x")

    def Update_Progress(
        self,
        Percentage: float,
        Status_Text: str = ""
    ) -> None:
        
        """
        Updates progress bar and status text.

        Args:
            Percentage (float): Progress percentage (0-100).
            Status_Text (str): Text to display.

        Example:
            Progress.Update_Progress(50, "Processing...")
        
        """
        
        self.Progress_Bar["value"] = Percentage
        if Status_Text:
            self.Status_Label["text"] = Status_Text
        self.update_idletasks()

    def Reset(self) -> None:

        """
        Resets progress bar and status to initial state.

        Example:
            Progress.Reset()
        
        """
        
        self.Progress_Bar["value"] = 0
        self.Status_Label["text"] = "Ready"
        self.update_idletasks()