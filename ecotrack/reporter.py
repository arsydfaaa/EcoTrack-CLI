import pandas as pd


def view_summary(file_path: str) -> None:
    """
    Read the carbon history file and display a summary report in the terminal.
    
    Args:
        file_path (str): The path to the CSV file containing emission data.
        
    Returns:
        None
    """
    try:
        # Load the CSV data into a Pandas DataFrame
        data = pd.read_csv(file_path)

        # Calculate the total sum of the specific column 'emission_kg'
        total_emission = data["emission_kg"].sum()

        # Display the formatted report to the user
        print("\n=================================")
        print("    CARBON FOOTPRINT SUMMARY     ")
        print("=================================")
        print(f"\n{data.to_string(index=False)}\n")  # to_string(index=False) makes it cleaner
        print(f"Total Carbon Footprint: {total_emission:.2f} kg CO2")
        print("=================================\n")
        
    except FileNotFoundError:
        print(f"Error: The file at '{file_path}' was not found. Please add data first.")