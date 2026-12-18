from tools import get_current_time, roll_dice, generate_password  # Importing utility functions


def execute_tool(question):
            if "time" in question.lower():
                current_time = get_current_time()
                return f"The current date and time is: {current_time}"
    
    
                
            elif "dice" in question.lower():
                dice_result = roll_dice()
                return f"You rolled a {dice_result}."
            
    
            elif "password" in question.lower():
                password_length = 12  # Default length
                return f"Generated password: {generate_password(password_length)}"


            else: 
                  return None  # Return None if no tool matches the question

            