letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
import random
print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))
#easy(without shuffling the order)
final_pass= ""

for password in range(1,nr_letters+1):
    final_pass+=random.choice(letters)

for password in range(1,nr_symbols+1):
    final_pass+=random.choice(symbols)

for password in range(1,nr_numbers+1):
    final_pass+=random.choice(numbers)

print(final_pass)

#hard(all characters after shuffled)
final_list = []

for password in range(1, nr_letters + 1):
    final_list += random.choice(letters)

for password in range(1, nr_symbols + 1):
    final_list += random.choice(symbols)

for password in range(1, nr_numbers + 1):
    final_list += random.choice(numbers)


random.shuffle(final_list)


shuffled_list=""
for i in final_list:
    shuffled_list+=i
print(shuffled_list)



