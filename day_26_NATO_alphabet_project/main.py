import pandas
data = pandas.read_csv("nato_phonetic_alphabet.csv")
dict_data = { row.letter : row.code for (index,row) in data.iterrows() }
word = input("Enter a word : ").upper()
nato = [dict_data[letter] for letter in word]
print(nato)




