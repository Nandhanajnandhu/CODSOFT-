import random
import string

def generatepassword(le):
    letters = string.ascii_letters
    digits = string.digits
    punctuation = string.punctuation

    all_characters = letters + digits + punctuation

    pswd = ''.join(random.choice(all_characters) for _ in range(le))
    return pswd

def main():
    print("Welcome to the Password Generator!")


    try:
        le = int(input("Enter the desired password length (e.g., 8, 12, 16): "))
        if le < 4:
            print("Password length should be at least 4 characters.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    pswd = generatepassword(le)
    print("\nYour generated password is:")
    print(pswd)

if __name__ == "__main__":
    main()