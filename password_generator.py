#Create a password generator
import re
import string
import secrets

#Create a function
def password_generator(length, nums, special_chars, uppercase, lowercase):
    #Add all characters
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation
    #Combine all characters together
    all_characters = letters + numbers + symbols
    #Generate password
    while True:
        password = ""
        for _ in range(length):
            password += secrets.choice(all_characters)

        constraints = [(nums, r'[0-9]'), (special_chars, fr'[{symbols}]'), (uppercase, r'[A-Z]'), (lowercase, r'[a-z]')]
        #Check the constraints
        if all(constraint <= len(re.findall(pattern, password)) for constraint, pattern in constraints):
            break

        return password


new_password = password_generator(4,1,1,1,1)
print(new_password)
