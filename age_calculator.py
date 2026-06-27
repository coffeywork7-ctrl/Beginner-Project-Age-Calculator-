# Write the main information first
name = input("Hello! What is your name?")
print(f"Nice to meet you, {name}.")

age_text = input("How old are you?")
age = int(age_text)

print(f"Wow! You will be {age + 5} in five years.")

user_input = input("Do you want me to guess your date of birth?").strip().lower()

if user_input.lower() in ["yes", "y", "sure"]:
    birth_year = 2026 - age 
    print(f"I think you were born in {birth_year}." )
    confirmation = input("Was I correct?").strip().lower()

    if confirmation in ["yes", "y"]:
        print("Amazing! My calculations are working.")
    else:
        print("Oops! Maybe I need to improve my Maths.")

elif user_input.lower() in ["no", "n"]:
    print(f"That's totally fine by me! Maybe next time.")

else:
    print("Oops! Please enter a valid Yes or No answer")