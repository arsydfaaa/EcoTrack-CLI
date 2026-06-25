
def user_input(text:str) -> float :
    '''
    Prompt the user for a numeric input and validate it.
    
    Args:
        text (str): The message to display to the user.
        
    Returns:
        float: A valid non-negative float number.
    '''
    while True: # Keep asking until a valid input is given
        try:
            data_input = float(input(f"{text}"))

            if data_input < 0 : # Reject negative numbers
                raise ValueError(f"Input cannot be negative! Try again.")
            
            else: # Return the value if it passes validation
                return data_input
            
        except ValueError as error_message: # Handle text inputs and negative values
            # Check if the error is from our custom negative number check
            if "Input" in str(error_message):
                print(error_message)
            else:
                print("Invalid input! Please enter a valid number.")