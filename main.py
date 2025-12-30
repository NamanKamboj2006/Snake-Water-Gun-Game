import random

options = {
    "snake": -1,
    "water": 0,
    "gun": 1
}

reverse_options = {-1: "snake", 0: "water", 1: "gun"}

UserInput = input("Enter Your Choice (snake, water, gun): ").lower()
UserChoice = options[UserInput]

ComputerChoice = random.choice(list(options.values()))

print("You chose:", reverse_options[UserChoice])
print("Computer chose:", reverse_options[ComputerChoice])

if UserChoice == ComputerChoice:
    print("Tie!")
elif (
    (UserChoice == -1 and ComputerChoice == 0) or
    (UserChoice == 0 and ComputerChoice == 1) or
    (UserChoice == 1 and ComputerChoice == -1)
):
    print("You Win!")
else:
    print("You Lose!")
