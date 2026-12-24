with open("sample.txt", "w") as file:
    file.write("Hello, SkillRev!\n")
    file.write("Learning Python File Handling.\n")

print("Data written successfully.")

with open("sample.txt", "r") as file:
    print("\nFile Contents:")
    print(file.read())

with open("sample.txt", "a") as file:
    file.write("Learning File Automation.\n")

print("Data appended successfully.")

with open("sample.txt", "r") as file:
    print("\nUpdated File Contents:")
    print(file.read())