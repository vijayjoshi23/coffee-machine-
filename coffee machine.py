MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk":0,
            "coffee": 18,
        },
        "cost": 150,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 250,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 280,
    }
}
machine = {
    "water":1000,
    "milk":1000,
    "coffee":1000,
    "money":0
}
off=False
n100=n50=n10=inp=0
def money_collector():
    global n100,n50,n10
    n100=int(input("Enter no. of 100 RS notes :"))
    n50=int(input("Enter no. of 50 RS notes :"))
    n10=int(input("Enter no. of 10 RS notes :"))
def check_ingredients():
    global inp
    if machine["water"]>=MENU[inp]["ingredients"]["water"] and machine["coffee"]>=MENU[inp]["ingredients"]["coffee"] and machine["milk"]>=MENU[inp]["ingredients"]["milk"]:
        return True
    else:
        return False
def next_proccess():
    if n100*100+n50*50+n10*10>=MENU[inp]["cost"]:
        machine["money"]+=n100*100+n50*50+n10*10
        print("Beep...Beep...Beep...Here is your coffee")
    else:
        print("Insufficient amount , money refunded") 
def ingredients_deduction():
    machine["water"]-=MENU[inp]["ingredients"]["water"]  
    machine["milk"]-=MENU[inp]["ingredients"]["milk"]  
    machine["coffee"]-=MENU[inp]["ingredients"]["coffee"]               
while off==False:
    inp=input("What would you like(espresso = 150 RS/latte = 250 RS/cappuccino = 280 RS):")
    if inp=="report":
        print(machine)
    elif inp=="off":
        off=True
    elif inp=="refill": 
        machine["water"]+=int(input("Enter quantity of water you want to add : "))
        machine["milk"]+=int(input("Enter quantity of milk you want to add : "))
        machine["coffee"]+=int(input("Enter quantity of coffee you want to add : "))  
    elif inp=="espresso" or inp=="latte" or inp=="cappuccino":
        if check_ingredients():
            money_collector()
            next_proccess()
            ingredients_deduction()
        else:
            print("Sorry!!,we have insufficient ingredients in machine")                         
    else:
        print("Invalid input!!")        