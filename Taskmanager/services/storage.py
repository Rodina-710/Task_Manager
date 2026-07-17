import json
from pathlib import Path

DATA_FILE = Path("data/tasks.json")

def load_tasks():
    """
    Laod all Tasks From the JSON file 
    """

    if not DATA_FILE.exists():
        return[]
    
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError:
        return []
    


def save_tasks(tasks):
    """
    SAve tasks to the JSON file 
    """

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)
         
