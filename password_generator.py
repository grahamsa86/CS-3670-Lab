import random
import string
from datetime import datetime

def generate_password(name, date_input, length=16):
    """
    Generate a random password with numbers, letters, and special characters.
    
    Args:
        name (str): User's name
        date_input (str): Current date in format YYYY-MM-DD
        length (int): Length of the password (default: 16)
    
    Returns:
        str: Generated password
    """
    # Define character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    # Combine all characters
    all_characters = lowercase + uppercase + digits + special_chars
    
    # Ensure password has at least one of each type
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(special_chars)
    ]
    
    # Fill the rest of the password with random characters
    password += random.choices(all_characters, k=length - 4)
    
    # Shuffle to avoid predictable pattern
    random.shuffle(password)
    
    return ''.join(password)

def validate_date(date_string):
    """Validate date format YYYY-MM-DD"""
    try:
        datetime.strptime(date_string, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def main():
    print("=" * 50)
    print("Random Password Generator")
    print("=" * 50)
    
    # Get user inputs
    name = input("\nEnter your name: ").strip()
    
    while not name:
        print("Name cannot be empty!")
        name = input("Enter your name: ").strip()
    
    date_input = input("Enter current date (YYYY-MM-DD): ").strip()
    
    while not validate_date(date_input):
        print("Invalid date format! Please use YYYY-MM-DD")
        date_input = input("Enter current date (YYYY-MM-DD): ").strip()
    
    # Generate password
    password = generate_password(name, date_input)
    
    # Display results
    print("\n" + "=" * 50)
    print(f"Password generated for: {name}")
    print(f"Date: {date_input}")
    print(f"\nYour secure password is:")
    print(f">>> {password} <<<")
    print("=" * 50)
    print("\nPassword strength:")
    print(f"- Length: {len(password)} characters")
    print("- Contains: uppercase, lowercase, numbers, and special characters")
    print("\n⚠️  Please store this password securely!")

if __name__ == "__main__":
    main()
