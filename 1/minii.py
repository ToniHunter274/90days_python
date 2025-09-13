current_year = 2025

first_name = input("what is your first name?")
last_name = input("what is your last name?") 
birth_year = int(input("when were you born?"))
fav_number = input("what is your favourite number?")

age = current_year - birth_year

print("\n--- PERSONAL INFO CARD ---")
print(f"Hello {first_name} {last_name}")
print(f"You are {age} years old")
print(f"Your favourite number is {fav_number}")

