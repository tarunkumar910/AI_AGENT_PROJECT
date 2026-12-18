from tools import get_current_time, roll_dice, generate_password, read_file #//! Importing utility functions
import os  #//! Importing the os module for file operations




def execute_tool(question):
            if "time" in question.lower():
                current_time = get_current_time()
                return f"The current date and time is: {current_time}"
    
     
                
            elif "dice" in question.lower():
                dice_result = roll_dice()
                return f"You rolled a {dice_result}."
            
    
            elif "password" in question.lower():
                password_length = 12  #//! Default length
                return f"Generated password: {generate_password(password_length)}"

            else: 
                  return None  #//! Return None if no tool matches the question


def read_file_content(question):
    if question.startswith("summary"):
                file_path = question[len("summary"):].strip()  #//! Extract the file path from the question
                try:
                    if not os.path.isfile(file_path):
                        return f"Error: '{file_path}' is not a valid file."

                    with open(file_path, 'r', encoding='utf-8') as file:
                        return file.read()

                except PermissionError:
                    return f"Error: Permission denied for '{file_path}'."

                except FileNotFoundError:
                    return f"Error: The file '{file_path}' was not found."

                except Exception as e:
                    return f"Error: {e}" 

    return question  #//! Return the original question if it doesn't start with "summary"