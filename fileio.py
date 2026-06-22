# Write data to file

with open("data.txt", "w") as file:
    file.write("Hello Akash\n")
    file.write("Welcome to Python File Handling")
    print()

# Read data from file

with open("data.txt", "r") as file:
    content = file.read()
    print(content)
print()

# Append data

with open("data.txt", "a") as file:
    file.write("\nThis line is added later.")

print("\nData appended successfully!")
print()