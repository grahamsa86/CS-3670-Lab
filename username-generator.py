from datetime import datetime

def generate_usernames(first_name, last_name, hire_date):
    """
    Generate various username formats from first name, last name, and hire date.
    
    Args:
        first_name (str): User's first name
        last_name (str): User's last name
        hire_date (str): User's hire date in format YYYY-MM-DD
    
    Returns:
        dict: Dictionary containing different username format options
    """
    
    # Parse hire date to extract year
    try:
        hire_date_obj = datetime.strptime(hire_date, "%Y-%m-%d")
        hire_year = str(hire_date_obj.year)
        hire_month_day = hire_date_obj.strftime("%m%d")
    except ValueError:
        print(f"Error: Invalid date format. Please use YYYY-MM-DD format.")
        return None
    
    # Normalize inputs
    first_lower = first_name.lower()
    last_lower = last_name.lower()
    first_initial = first_name[0].lower()
    last_initial = last_name[0].lower()
    
    # Generate various username formats
    usernames = {
        "firstname.lastname": f"{first_lower}.{last_lower}",
        "firstnamelastname": f"{first_lower}{last_lower}",
        "first_last": f"{first_lower}_{last_lower}",
        "initials_year": f"{first_initial}{last_initial}{hire_year}",
        "firstname_year": f"{first_lower}{hire_year}",
        "firstname_monthday": f"{first_lower}{hire_month_day}",
        "firstinitial_lastname": f"{first_initial}{last_lower}",
        "firstname_lastinitial": f"{first_lower}{last_initial}",
        "lastname_firstname": f"{last_lower}{first_lower}",
        "lastname_year": f"{last_lower}{hire_year}",
        "first3_last3_year": f"{first_lower[:3]}{last_lower[:3]}{hire_year}",
    }
    
    return usernames


def main():
    print("=" * 50)
    print("Username Generator")
    print("=" * 50)
    
    # Get user input
    first_name = input("\nEnter first name: ").strip()
    last_name = input("Enter last name: ").strip()
    hire_date = input("Enter hire date (YYYY-MM-DD): ").strip()
    
    # Validate inputs
    if not first_name or not last_name or not hire_date:
        print("Error: All fields are required.")
        return
    
    # Generate usernames
    usernames = generate_usernames(first_name, last_name, hire_date)
    
    if usernames:
        print("\n" + "=" * 50)
        print("Generated Usernames:")
        print("=" * 50)
        
        for format_name, username in usernames.items():
            print(f"{format_name:.<30} {username}")
        
        print("=" * 50)


if __name__ == "__main__":
    main()
