import subprocess
import json

Days_Translation_Dictionary = {
    'Lunes': 'MON', 
    'Martes': 'TUE', 
    'Miercoles': 'WED', 
    'Jueves': 'THU', 
    'Viernes': 'FRI', 
    'Sabado': 'SAT', 
    'Domingo': 'SUN'
}

def Create_Scheduled_Tasks(Tasks_List, Program_Path):

    """
    Creates scheduled tasks in Windows Task Scheduler based on a list of dictionaries containing days and times.
    
    Parameters:
        Tasks_List (list):  A list of dictionaries, each one with the keys "Day" and "Time".
                            For example: [{"Day": "MON", "Time": "09:00"}, {"Day": "WED", "Time": "14:30"}]
        Program_Path (str): The full path to the program or script to run.
                            For example: "C:\\Users\\YourUser\\Documents\\MyApp\\app.py"
        
    Returns:
        list: A list of the names of the successfully created tasks.
        
    """
    
    Created_Tasks = []
    
    # Replace forward slashes with backslashes in the program path.
    Program_Path = Program_Path.replace("/", "\\")
    
    # Enclose the program path in double quotes.
    Program_Path = f'"{Program_Path}"'
    
    # Extract the program name from the path (removing quotes for parsing).
    Program_Name = Program_Path.strip('"').split("\\")[-1].split(".")[0]
    
    # Iterate over each dictionary in the list.
    for Task_Info in Tasks_List:
        
        Day = Task_Info["Day"]
        Time = Task_Info["Time"]
        
        # Create a unique name for the task based on day, time, and program name.
        Time_In_Name = Time.replace(":", "")
        Task_Name = f"{Program_Name}_{Day}{Time_In_Name}"
        
        # Format the command to create the task using schtasks.
        Command = f'schtasks /create /tn "{Task_Name}" /tr {Program_Path} /sc weekly /d {Day} /st {Time} /f'
        
        try:
            # Run the command to create the task and capture the output.
            result = subprocess.run(Command, shell=True, check=True, text=True, capture_output=True)
            
            # Print the output for debugging purposes.
            print(f"Task {Task_Name} created successfully. Output:\n{result.stdout}")
            
            # If no exceptions, the task was created successfully.
            Created_Tasks.append(Task_Name)
            
        except subprocess.CalledProcessError as e:
            # Print the error message for debugging purposes.
            print(f"Failed to create task {Task_Name}. Error: {e.stderr}")
            
    return Created_Tasks

def Extract_Schedule(Json_Path: str):

    # Open the JSON file.
    with open(Json_Path, "r") as File:
        # Parse the JSON data into a Python dictionary.
        Settings = json.load(File)

    # Extract the "Schedule" list from the nested dictionaries.
    Schedule = Settings["Application_Settings"]["Startup_Schedule"]["Schedule"]

    Schedule = list(map(
                        lambda Schedule_Item: {
                            'Day': Days_Translation_Dictionary.get(Schedule_Item['Day'], Schedule_Item['Day']), 
                            'Time': Schedule_Item['Time']
                        }, 
                        Schedule
                    ))

    return Schedule
