import art
print(art.logo)
# TODO-1: Ask the user for input
temp = True
empty_dict={}
while temp:
    name =input("What is your name ?   :")
    bid =int(input("What is your bid ?   :"))


# TODO-2: Save data into dictionary {name: price}
    empty_dict[name]=bid
# TODO-3: Whether if new bids need to be added
    bidders =input("Are there any other bidders ? Type 'yes' or 'no'.\n").lower()
    if bidders == "yes":
       print("\n"* 100)
    else:
        temp = False
# TODO-4: Compare bids in dictionary
max_bid=-1
for key in empty_dict:
    if empty_dict[key] > max_bid:
        max_bid = empty_dict[key]
        name=key

print(f"The winner is {name} with a bid of ${max_bid}")




