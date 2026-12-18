import random 
import secrets
import string
from datetime import datetime









def get_current_time():
    """Returns the current date and time as a formatted string."""
    return datetime.now().strftime("%d-%m-%y %H:%M:%S")



 
def roll_dice():
    """Rolls a six-sided die and returns the result."""
    return random.randint(1, 6)

def generate_password(length=12):
    """Generates a random password of the specified length."""
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

 
def read_file(file_path):
    try:
       with open(file_path, 'r') as file:
           return file.read()
    except FileNotFoundError:
        return f"Error: The file '{file_path}' was not found."


