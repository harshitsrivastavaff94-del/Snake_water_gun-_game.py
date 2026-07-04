import random
def game_result(user,computer):
    if(user==computer):
        return "Match is Draw!"
    elif(
        (user=='s' and computer=='w') or
        (user=='g' and computer=='s') or 
        (user=='w' and computer=='g')
    ):
        return "Congratulations! You Won The Match"
    else:
        return "Sorry user you Loose the game , Better try next time! "

choices=["s","w","g"]
print("Hey Player! I'm computer,I Welcomes you ")
print("This game is simple , game rule is => [gun (g) beats snake (s)] and  [snake (s) beats water (w) ] and [water (w) beats gun (g)] !")

user_input=input("Hey User! Take a Choice => s/w/g:").lower()
computer_choice=random.choice(choices)
if(user_input not in choices):
    print("Invalid Input please take input like s/w/g")
else:
    print(f"User select : {user_input}")
    print(f"computer select : {computer_choice}")

    result=game_result(user_input,computer_choice)
    print("Result is : ",result)
  


