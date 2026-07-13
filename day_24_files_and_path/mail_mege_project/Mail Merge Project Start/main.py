#TODO: Create a letter using starting_letter.txt
CONSTANT = "[name]"
with open("./Input/Letters/starting_letter.txt" , "r") as file:
    content = file.read()
with open("./Input/Names/invited_names.txt") as names:
    name_content = names.readlines()
    new_name_without_new_line = []
    for item in name_content:
        new_name_without_new_line.append (item.strip())
for person_name in new_name_without_new_line:
    name = person_name
    new_file = content.replace(CONSTANT, person_name)
    with open(f"./Output/ReadyToSend/Letter_for_{person_name}.txt" , "w") as file:
        file.write(new_file)


