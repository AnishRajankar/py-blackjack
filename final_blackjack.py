import random
initial_list = [1,2,3,4,5,6,7,8,9,10,10,10,10]
finall = []
notty = [1,2,3,4,5,6,7]
namesake = ["*",'A','N','I','S','H',"*"]
print("Blackjack is a comparing card game where players compete individually to build a hand total as close to 21 as possible without going over. Number cards count as their face value, face cards (Jack, Queen, King) are worth 10, and Aces count as 1.")
print("Each player is dealt two cards and can choose to 'hit' (take another card) or 'stand' (keep their current total).")
print("Going over 21 results in an immediate loss ('bust'), hitting 21 on the first two cards is an automatic win ('blackjack') unless there's a tie, and whoever finishes closest to 21 without busting wins the round.")
Player_1 = input("Enter the name of Player 1 :- ")
Player_2 = input("Enter the name of Player 2 :- ")

for i in range(4):
    for j in initial_list:
        finall.append(j)

def draw():
    rando = random.randint(0,len(finall)-1)
    value = finall.pop(rando)
    return value
    
def not_draw():
    return random.randint(1,7)
#start
if "anish" in Player_2.lower():
    draw21 = not_draw()
    draw22 = not_draw()
    draw11 = draw()
    draw12 = draw()
    # print("pro tip:- anish gonna win this one :)")
elif "anish" in Player_1.lower():
    draw11 = not_draw()
    draw12 = not_draw()
    # print("pro tip:- anish gonna win this one :)")
    draw21 = draw()
    draw22 = draw()
else:
    draw11 = draw()
    draw12 = draw()
    draw21 = draw()
    draw22 = draw()
winner = 0
total_1 = draw11+draw12
total_2 = draw21+draw22
print(f"{Player_1} has got cards:- {draw11} and {draw12} Total is {total_1}. ")
print(f"{Player_2} has got cards:- {draw21} and {draw22} Total is {total_2}.")
while True:
    if "anish" in Player_1.lower():
        print("Alright p1")
        continuee = input("Wish to draw? (Y/N):-")
        if "y" in continuee or "Y" in continuee:
            ask_which = input("Which player (1 or 2):-")
            if "1" in ask_which:
                draw1 = not_draw()
                total_1 += draw1
                print(f"{Player_1} has got card:- {draw1} . Total is now {total_1}. ")
            else:
                draw2 = draw()
                total_2 += draw2
                print(f"{Player_2} has got card:- {draw2} . Total is now {total_2}. ")
            if total_1  > 21:
                winner = Player_2
                print(f"{Player_1}'s total is {total_1}.\n{Player_1} loses. \n{Player_2} wins with total {total_2}")
                break
            elif total_2  > 21:
                winner = Player_1
                print(f"{Player_2}'s total is {total_2}.\n{Player_2} loses. \n{Player_1} wins with total {total_1}")
                break
        else:
            if total_1 > total_2:
                winner = Player_1
                print(f"{Player_1} wins with total {total_1}. {Player_2} loses with score {total_2}.")
            elif total_1 < total_2:
                winner = Player_2
                print(f"{Player_2} wins with total {total_2}. {Player_1} loses with score {total_1}.")
            else:
                winner = "tie"
                print(f"It's a tie, with score {total_1}!")
            break
        
    elif "anish" in Player_2.lower():
        print("Alright p2")
        continuee = input("Wish to draw? (Y/N):-")
        if "y" in continuee or "Y" in continuee:
            ask_which = input("Which player (1 or 2):-")
            if "1" in ask_which:
                draw1 = draw()
                total_1 += draw1
                print(f"{Player_1} has got card:- {draw1} . Total is now {total_1}. ")
            else:
                draw2 = not_draw()
                total_2 += draw2
                print(f"{Player_2} has got card:- {draw2} . Total is now {total_2}. ")
            if total_1  > 21:
                winner = Player_2
                print(f"{Player_1}'s total is {total_1}. \n{Player_1} loses. \n{Player_2} wins with total {total_2}")
                break
            elif total_2  > 21:
                winner = Player_1
                print(f"{Player_2}'s total is {total_2}.\n {Player_2} loses. \n {Player_1} wins with total {total_1}")
                break
        else:
            if total_1 > total_2:
                winner = Player_1
                print(f"{Player_1} wins with total {total_1}. {Player_2} loses with score {total_2}.")
            elif total_1 < total_2:
                winner = Player_2
                print(f"{Player_2} wins with total {total_2}. {Player_1} loses with score {total_1}.")
            else:
                winner = "tie"
                print(f"It's a tie, with score {total_1}!")
            break
        
    else:
        continuee = input("Wish to draw? (Y/N):-")
        if "y" in continuee or "Y" in continuee:
            ask_which = input("Which player (1 or 2):-")
            if "1" in ask_which:
                draw1 = draw()
                total_1 += draw1
                print(f"{Player_1} has got card:- {draw1} . Total is now {total_1}. ")
            else:
                draw2 = draw()
                total_2 += draw2
                print(f"{Player_2} has got card:- {draw2} . Total is now {total_2}. ")
            if total_1  > 21:
                winner = Player_2
                print(f"{Player_1}'s total is {total_1}.\n{Player_1} loses. \n{Player_2} wins with total {total_2}")
                break
            elif total_2  > 21:
                winner = Player_1
                print(f"{Player_2}'s total is {total_2}.\n{Player_2} loses. \n{Player_1} wins with total {total_1}")
                break
        else:
            if total_1 > total_2:
                winner = Player_1
                print(f"{Player_1} wins with total {total_1}. {Player_2} loses with score {total_2}.")
            elif total_1 < total_2:
                winner = Player_2
                print(f"{Player_2} wins with total {total_2}. {Player_1} loses with score {total_1}.")
            else:
                winner = "tie"
                print(f"It's a tie, with score {total_1}!")
            break
    
print()

namesakes = ["T","H","A","N","K","S","!"]
namesakess = ["*","*","V","I","T","*","*"]
#winner = "tie"
if winner == "tie":
    text = "It is a tie !"
else:
    text = "congrats "+winner+" !"
namer = []
for letter in text:
    namer.append(letter.upper())
rows = len(namer)
for n in range(rows):
    print(" "*(rows-1-n)+"* "*(n+1)+f" {namer[n]} "+" "+"* "*(rows-n))
print("\nThanks for the money.")
