from datetime import datetime
import hashlib

def generate_user_id(username, date_of_birth):
    """
    Generate a user ID number based on username and date of birth.
    
    Args:
        username (str): User's username
        date_of_birth (str): User's date of birth in format YYYY-MM-DD
    
    Returns:
        dict: Dictionary containing different user ID format options
    """
    
    # Parse date of birth
    try:
        dob_obj = datetime.strptime(date_of_birth, "%Y-%m-%d")
        birth_year = dob_obj.year
        birth_month = dob_obj.month
        birth_day = dob_obj.day
        dob_compact = dob_obj.strftime("%Y%m%d")
    except ValueError:
        print(f"Error: Invalid date format. Please use YYYY-MM-DD format.")
        return None
    
    # Create hash-based ID (deterministic, unique)
    hash_input = f"{username}{date_of_birth}"
    hash_value = hashlib.md5(hash_input.encode()).hexdigest()
    numeric_hash = int(hash_value[:8], 16) % 10000000  # Convert first 8 chars of hex to number
    
    # Generate various user ID formats
    user_ids = {
        "numeric_hash": f"{numeric_hash:07d}",
        "username_dob": f"{username}{dob_compact}",
        "dob_username_hash": f"{dob_compact}{int(hash_value[:6], 16) % 10000:04d}",
        "year_month_day_hash": f"{birth_year}{birth_month:02d}{birth_day:02d}{int(hash_value[:4], 16) % 1000:03d}",
        "sequential_format": f"{birth_year % 100:02d}{birth_month:02d}{birth_day:02d}{numeric_hash % 10000:04d}",
        "username_hash": f"{username}{int(hash_value[:4], 16) % 100000:05d}",
    }
    
    return user_ids


def main():
    print("=" * 60)
    print("User ID Number Generator")
    print("=" * 60)
    
    # Get user input
    username = input("\nEnter username: ").strip()
    date_of_birth = input("Enter date of birth (YYYY-MM-DD): ").strip()
    
    # Validate inputs
    if not username or not date_of_birth:
        print("Error: All fields are required.")
        return
    
    # Generate user IDs
    user_ids = generate_user_id(username, date_of_birth)
    
    if user_ids:
        print("\n" + "=" * 60)
        print("Generated User IDs:")
        print("=" * 60)
        
        for format_name, user_id in user_ids.items():
            print(f"{format_name:.<35} {user_id}")
        
        print("=" * 60)


if __name__ == "__main__":
    main()
