import os
import csv
from datetime import datetime 
from ecotrack import user_input, calculate_emissions, view_summary
FILE_PATH = "C:/Python/Python Library/Pandas First Project/data/carbon_history.csv"

def main():
   initialize_csv()

   while True:
       clear_screen()
       display_menu()

       data_input = input(f"Choose a menu (1/2/3): ").strip()

       if data_input == "1":
            clear_screen()
            print("--- LOG NEW ACTIVITY ---")
            category = input("Enter category (e.g., electricity, gasoline): ").strip()
            value = user_input(f"Enter the amount for {category}: ")

            try:
                emissions = calculate_emissions(category, value)
                current_date = datetime.now().strftime("%Y-%m-%d")

                with open(FILE_PATH, mode="a", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow([current_date, category.lower(), value, emissions])
                
                print(f"\nData successfully saved! Total Emission: {emissions:.2f} kg CO2")
                input(f"Press Enter to return main menu...")

            except ValueError as error:
                print(f"{error}")
                input(f"Press Enter to return main menu...")

       elif data_input == "2":
           clear_screen()
           view_summary(FILE_PATH)
           input(f"Press Enter to return main menu...")

       elif data_input == "3" :
           print("\nThank you for using EcoTrack! Goodbye.")
           break
       
       else:
           print("Invalid choice! Please select 1, 2, or 3.")
           input("Press Enter to try again...")
           

def display_menu():
    print("=== WELCOME TO ECOTRACK CLI ===")
    print("1. Log New Carbon Activity")
    print("2. View Emission Summary Report")
    print("3. Exit Program")
    print("===============================")
    
def clear_screen() -> None: 
    '''
    Clears the terminal screen based on the user's operating system.
    '''
    os.system('cls' if os.name == 'nt' else 'clear')

def initialize_csv() -> None:
    """Create the CSV file with headers if it doesn't exist yet."""

    if not os.path.exists(FILE_PATH):

        with open(FILE_PATH, mode="w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow(["date", "category", "value", "emission_kg"])


main()