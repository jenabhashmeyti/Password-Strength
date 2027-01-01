import getpass

username = input("Enter username:")
password = getpass.getpass("Enter password:")
birthyear = input("Enter your birthyear:")

password_strength=0
upper_lower=0
has_8character=False
is_not_common_password=False
username_password_not_same=False
has_symbol=False
has_digit=False
has_upper_character=False
has_lower_character=False
password_without_birthyear=False
has_upper_lower=False

bad_password = ["123456", "12345678", "qwerty", "12345", "password", "admin", "welcome"]
symbols = ["!", "@", "#", "$", "%"]

if len(password)>=8 :
    password_strength+=1
    has_8character=True

if password.lower() not in bad_password:
    password_strength+=1
    is_not_common_password=True

if username.lower() != password.lower():
    password_strength+=1
    username_password_not_same=True

if birthyear.isdigit():
    if 1995 <= int(birthyear) <= 2026 :
        if birthyear not in password:
            password_without_birthyear=True
            password_strength+=1

for chr in password:
    if has_symbol == False :
        if chr in symbols:
            password_strength+=1
            has_symbol=True

    if has_digit == False :
        if chr.isdigit():
            password_strength+=1
            has_digit=True

    if has_lower_character == False :
        if chr.islower():
            upper_lower+=1
            has_lower_character=True

    if has_upper_character == False :
        if chr.isupper():
            upper_lower+=1
            has_upper_character=True

    if upper_lower == 2:
        has_upper_lower=True
        password_strength+=1
        upper_lower = 0

    if password_strength == 7:
        break
    
check_rools=[has_8character, is_not_common_password, username_password_not_same, has_symbol, has_digit, has_upper_lower, password_without_birthyear]
pass_or_notpass=[
    "Has 8 characters.✅",
    "Length must be at least 8 characters.❌",

    "Password is NOT too common.✅",
    "Password is too common.❌",

    "Password is not the same as the username.✅",
    "Password must not be the same as username.❌",

    "Has special character.✅",
    "Must contain at least one special character.❌",

    "Has number.✅",
    "Must contain at least one digit (0-9).❌",

    "Has uppercase and lowercase letters.✅",
    "Must contain both uppercase and lowercase letters.❌",

    "Password without birthyear.✅",
    "Password with birthyear or password not true.❌"
]

print(f"Password Strength: {password_strength}/7")

if password_strength<3 :
    print("Level: Weak")
elif 3<=password_strength<=4 :
    print("Level: Medium")
else:
    print("Level: Strong")

j=0
for i in check_rools:
    if i == True:
        print(pass_or_notpass[j])
    else:
        print(pass_or_notpass[j+1])
    j+=2