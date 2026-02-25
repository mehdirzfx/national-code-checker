from colorama import Fore, init
from art import text2art
import subprocess
import sys

# Initialize colorama
init(autoreset=True)

def clear_screen():
    """Clear the screen"""
    if sys.platform.startswith('win'):
        subprocess.run('cls', shell=True)
    else:
        subprocess.run('clear', shell=True)

def display_banner():
    """Display program banner"""
    clear_screen()
    banner = text2art("S3NAT0R")
    print(Fore.CYAN + banner)
    print(Fore.YELLOW + "Check & Validator Iranian National Code")
    print("=" * 37)
    print(Fore.WHITE + "Type 'exit' or press Ctrl+C to quit")

def validate_national_code(code: str) -> bool:
    """
    Validate Iranian National Code
    Args:
        code: 10-digit national code string
    Returns:
        bool: True if valid, False otherwise
    """
    # Remove spaces and dashes
    code = code.strip().replace(" ", "").replace("-", "")
    
    if not (code.isdigit() and len(code) == 10):
        return False
    
    # Calculate sum with coefficients
    total = sum(int(code[i]) * (10 - i) for i in range(9))
    remainder = total % 11
    
    # Check control digit
    control_digit = int(code[9])
    if remainder < 2:
        return control_digit == remainder
    return control_digit == 11 - remainder

def main():
    """Main program function"""
    display_banner()
    
    while True:
        print(Fore.WHITE + "\n" + "=" * 37)
        
        # Get national code from user
        code = input(Fore.CYAN + "🔢 Enter national code: " + Fore.WHITE)
        
        # Check for exit
        if code.lower() in ['exit', 'quit', 'q']:
            print(Fore.YELLOW + "\n👋 Goodbye!")
            break
        
        # Skip empty input
        if not code.strip():
            continue
        
        # Validate
        if validate_national_code(code):
            print(Fore.GREEN + f"✅ National code {code} is VALID ✓")
        else:
            print(Fore.RED + f"❌ National code {code} is INVALID ✗")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(Fore.YELLOW + "\n\n👋 Goodbye!")