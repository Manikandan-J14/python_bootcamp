MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
money = 0
continue_dispense = True
while continue_dispense:

    def get_user_choice():
        user_input=input("What would you like? (espresso/latte/cappuccino): ").lower()
        return user_input
    user_choice=get_user_choice()

    if user_choice == "off":
        continue_dispense = False

    else:

        def report():
            if user_choice == "report":
                for key in resources:
                    print(f"{key} : {resources[key]}")
                print(f"money : {money}")
        report()
        if user_choice not in MENU:
            if user_choice != "report":
                print("Not available.")
                continue_dispense = False
        else:
            def check_resources(input_user):
                if input_user in MENU:
                    ingredients=MENU[input_user]["ingredients"]
                    for items in ingredients:
                        resource_1=ingredients[items]
                        if items in resources:
                            if resource_1 > resources[items]:
                                print(f"Sorry there is not enough {items}.")
                                return False
                    return ingredients
            ingredients_deduct=check_resources(user_choice)
            if ingredients_deduct != False:
                def input_coins():
                    print("Please insert coins.")
                    quarters = float(input("how many quarters?: ")) * 0.25
                    dimes = float(input("how many dimes?: ")) * 0.10
                    nickles = float(input("how many nickles?: ")) * 0.05
                    pennies = float(input("how many pennies?: ")) * 0.01
                    sum_pennies = quarters + nickles + dimes + pennies
                    return sum_pennies
                sum_coins = input_coins()

                def enough_coins_check(a):
                    required = MENU[user_choice]["cost"]
                    if required > a:
                        return "Sorry that's not enough money. Money refunded."
                    else:
                        change = sum_coins - required
                        change = round(change , 2)
                        global money
                        money += required
                        if change > 0:
                            print(f"Here is ${change} in change.")
                            print(f"Here is your {user_choice} ☕️. Enjoy!")
                            return "Successful"
                        else:
                            print(f"Here is your {user_choice} ☕️. Enjoy!")
                            return "Successful"
                money_enough=enough_coins_check(sum_coins)
                if money_enough!= "Successful":
                    print(money_enough)
                    continue_dispense = False
                def successful_transaction():
                    if money_enough == "Successful":
                        for items in ingredients_deduct:
                            x=(ingredients_deduct[items])
                            if items in resources:
                                resources[items] = resources[items] - x

                successful_transaction()

