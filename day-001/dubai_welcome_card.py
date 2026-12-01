# Day 1 — Dubai Welcome Card
# Class 1 practice: print, variables, input, data types, and f-strings.

print("Dubai Welcome Card")
print("Answer a few short questions and I'll print a card for you.\n")

name = input("What's your name? ")
home_city = input("Which city are you from? ")
favourite_place = input("What's your favourite place in Dubai? ")
days_text = input("How many days will you stay? ")
days = int(days_text)

border = "=" * 46

print()
print(border)
print("            DUBAI WELCOME CARD")
print(border)
print(f"  Welcome to Dubai, {name}!")
print(f"  You arrived from {home_city}.")
print(f"  Favourite place to visit: {favourite_place}")
print(f"  You have {days} days to explore the city.")
print(border)
print("  Have a wonderful stay!")
print(border)
