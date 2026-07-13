import pandas
data = pandas.read_csv("nato_phonetic_alphabet.csv")
dict_data = { row.letter : row.code for (index,row) in data.iterrows() }

word = input("Enter a word : ").upper()
is_letters_only = True
while is_letters_only :
    try:
        nato = [dict_data[letter] for letter in word]
        is_letters_only = False
    except KeyError:
        print("Sorry only letters in alphabet please..")
        word = input("Enter a word : ").upper()
    else:
        print(nato)




