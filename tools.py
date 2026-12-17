from datetime import datetime
import random
import secrets
import string

def get_current_time():
    """Returns the current date and time as a string in the format DD-MM-YYYY HH:MM:SS AM/PM."""
    return datetime.now().strftime("%m-%d-%Y %I:%M:%S %p")

def roll_dice():
    """Simulates rolling a six-sided die and returns the result."""
    return random.randint(1, 6)

def generate_password(length=12):
    """Generates a random password"""
    characters = (
        string.ascii_letters + 
        string.digits + 
        string.punctuation       
    )
    password = ""
    for _ in range(length):
        password += secrets.choice(characters)
    return password

def read_text_file(filename):            
    """Reads the content of a text file and returns it as a string."""
    try:
        with open(filename, 'r') as file:
            return file.read()
    except FileNotFoundError:
        return f"Error: The file '{filename}' was not found."
