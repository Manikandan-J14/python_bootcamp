import art

def add(n1, n2):
    return n1 + n2

def sub(n1,n2):
    return n1 - n2

def mul(n1,n2):
    return n1 * n2

def divide(n1,n2):
    return n1 / n2

calc_dict={
    "+" : add,
    "-" : sub,
    "*" :mul,
    "/" :divide,
}
def calculator():
    print(art.logo)
    continue_calc = True
    first_num = float(input("What's the first number ?:   "))
    while continue_calc:
        for key in calc_dict:
            print(key)
        operator = input("Pick an operation   :")
        second_num = float(input("What's the next number ?:   "))
        result = calc_dict[operator](first_num, second_num)
        print(f"{first_num} {operator} {second_num} = {result}")
        resume = input(f"Type 'y' to continue calculation with {result} or type 'n' to start a new calculation : ").lower()
        if resume == "y":
            first_num = result
        else:
            continue_calc=False
            print("\n" * 25)
            calculator()
calculator()







