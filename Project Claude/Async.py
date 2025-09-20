import asyncio
from typing import Callable, Any, Optional, Dict
from concurrent.futures import ThreadPoolExecutor
from functools import partial
import tkinter as Tk
from Errors import File_Operation_Error

class Async_Operation_Manager:

    """
    Manages asynchronous operations in the UI.

    This class handles running operations in background threads while 
    keeping the UI responsive.

    Attributes:
        Max_Workers (int): Maximum number of worker threads.
        Thread_Pool (ThreadPoolExecutor): Pool for running operations.
    
    """

    def __init__(
        self,
        Max_Workers: int = 4
    ):
        self.Max_Workers = Max_Workers
        self.Thread_Pool = ThreadPoolExecutor(max_workers=Max_Workers)
        self._Running_Tasks: Dict[str, asyncio.Task] = {}

    async def Run_Async(
        self,
        Operation: Callable,
        *args,
        Task_Id: Optional[str] = None,
        On_Progress: Optional[Callable] = None,
        **kwargs
    ) -> Any:
        
        """
        Runs an operation asynchronously.

        Args:
            Operation (Callable): The function to run.
            *args: Positional arguments for the operation.
            Task_Id (str, optional): Unique ID for the task.
            On_Progress (Callable, optional): Progress callback.
            **kwargs: Keyword arguments for the operation.

        Returns:
            Any: The operation result.

        Example:
            Result = await Async_Manager.Run_Async(process_file, file_path)
        
        """
        
        if Task_Id and Task_Id in self._Running_Tasks:
            raise ValueError(f"Task {Task_Id} is already running")
            
        loop = asyncio.get_event_loop()
        
        if On_Progress:
            kwargs["progress_callback"] = On_Progress
            
        # Create the task
        Task = loop.create_task(
            self._Run_In_Executor(Operation, *args, **kwargs)
        )
        
        if Task_Id:
            self._Running_Tasks[Task_Id] = Task
            
        try:
            return await Task
        finally:
            if Task_Id:
                del self._Running_Tasks[Task_Id]

    async def _Run_In_Executor(
        self,
        Function: Callable,
        *args,
        **kwargs
    ) -> Any:
        
        """
        Runs a function in the thread pool.

        Args:
            Function (Callable): The function to run.
            *args: Positional arguments.
            **kwargs: Keyword arguments.

        Returns:
            Any: The function result.
        
        """
        
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(
            self.Thread_Pool,
            partial(Function, *args, **kwargs)
        )

    def Cancel_Task(
        self,
        Task_Id: str
    ) -> None:
        
        """
        Cancels a running task by ID.

        Args:
            Task_Id (str): ID of the task to cancel.

        Example:
            Async_Manager.Cancel_Task("file_process_1")
        
        """
        
        if Task_Id in self._Running_Tasks:
            self._Running_Tasks[Task_Id].cancel()

    async def Cancel_All_Tasks(self) -> None:

        """
        Cancels all running tasks.

        Example:
            await Async_Manager.Cancel_All_Tasks()
        
        """
        
        for Task in self._Running_Tasks.values():
            Task.cancel()
            
        self._Running_Tasks.clear()

    def Is_Task_Running(
        self,
        Task_Id: str
    ) -> bool:
        
        """
        Checks if a task is currently running.

        Args:
            Task_Id (str): ID of the task to check.

        Returns:
            bool: True if task is running, False otherwise.

        Example:
            Is_Running = Async_Manager.Is_Task_Running("file_process_1")
        
        """
        
        return Task_Id in self._Running_Tasks

class UI_Update_Manager:

    """
    Manages UI updates from background threads.

    This class ensures safe UI updates when running async operations.

    Attributes:
        Root (Tk.Tk): The root window instance.
    
    """

    def __init__(
        self,
        Root: Tk.Tk
    ):
        self.Root = Root

    def Safe_Update(
        self,
        Widget: Any,
        Attribute: str,
        Value: Any
    ) -> None:
        
        """
        Safely updates a widget attribute from any thread.

        Args:
            Widget (Any): The widget to update.
            Attribute (str): The attribute to change.
            Value (Any): The new value.

        Example:
            UI_Manager.Safe_Update(label, "text", "Processing...")
        
        """
        
        self.Root.after(
            0,
            lambda: Widget.configure(**{Attribute: Value})
        )

    def Update_Progress(
        self,
        Progress_Bar: Any,
        Value: float,
        Status_Label: Optional[Any] = None,
        Status_Text: Optional[str] = None
    ) -> None:
        
        """
        Updates progress bar and optional status label.

        Args:
            Progress_Bar (Any): The progress bar widget.
            Value (float): Progress value (0-100).
            Status_Label (Any, optional): Label to update.
            Status_Text (str, optional): New status text.

        Example:
            UI_Manager.Update_Progress(progress, 50, status, "Halfway...")
        
        """
        
        def Update():
            Progress_Bar["value"] = Value
            if Status_Label and Status_Text:
                Status_Label["text"] = Status_Text
                
        self.Root.after(0, Update)

    def Show_Error(
        self,
        Message: str,
        Title: str = "Error"
    ) -> None:
        
        """
        Shows an error message dialog.

        Args:
            Message (str): The error message.
            Title (str): Dialog title.

        Example:
            UI_Manager.Show_Error("Operation failed", "Process Error")
        
        """
        
        from tkinter import messagebox
        self.Root.after(
            0,
            lambda: messagebox.showerror(Title, Message)
        )