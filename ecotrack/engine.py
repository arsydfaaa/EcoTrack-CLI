from difflib import get_close_matches

# Emission factors represented in kg CO2 per unit
EMISSION_FACTORS = {
    "electricity"     : 0.85, # per KWh
    "gasoline"        : 2.31, # per Liter
    "diesel"          : 2.68, # per Liter
    "lpg"             : 2.98, # per Kg
    "meat_consumption": 27.0, # per Kg
    "flight_short"    : 0.15  # per Km
}




def typo_corrections(input_user:str) -> str | None:
    '''
    Check for typos and return the closest matching emission category.
    
    Args:
        input_user (str): The raw text category entered by the user.
        
    Returns:
        str | None: The matched category string if found, otherwise None.
    '''
    # Convert input to lowercase to ensure case-insensitive matching
    lower_case = input_user.lower() 
    
    # Find the closest match in EMISSION_FACTORS with a 60% confidence threshold (cutoff)
    suggestion = get_close_matches(lower_case, EMISSION_FACTORS, n=1, cutoff=0.6) 

    if suggestion: 
        # Return the best match from the suggestion list
        return suggestion[0]
    
    else:
        # Return None if no close match is found
        return None
    




def calculate_emissions(category: str, value: float)-> float:
    '''
    Calculate the total carbon emissions for a given category and activity value.
    
    Args:
        category (str): The activity category (e.g., 'electricity', 'gasoline').
        value (float): The numeric quantity of the activity.
        
    Returns:
        float: The calculated emissions in kg CO2.
        
    Raises:
        ValueError: If the category is not found in the database.
    '''
   
   # Check for potential typos and find the closest matching category
    suggestion = typo_corrections(category)
        
    if suggestion in EMISSION_FACTORS.keys(): 
        # Calculate emissions using the correct emission factor
        total_emissions = EMISSION_FACTORS[suggestion] * value
        return total_emissions
    
    else: 
        # Raise an error to be handled by the main application loop
        raise ValueError(f"{category} is not found in the database!")
