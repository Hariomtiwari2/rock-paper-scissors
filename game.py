import random
item_list = ["Rock" , "Paper" , "Scissor"]

while True :
        try:
      
   
            user_choice = input("Enter Your move = Rock , Paper , Scissor =  ").capitalize()

            if user_choice not in item_list:
                raise ValueError("Invalid Choice")
      
            break
    
        except ValueError:
            print("❌ Wrong input! Please enter only Rock, Paper, or Scissor.\n")
      

comp_choice = random.choice(item_list)

print(f"User Choice = {user_choice}, computer choice = {comp_choice}")

if user_choice == comp_choice:
            print("Match tie")

elif user_choice == "Rock":
            if comp_choice == "Paper":
                    print("computer wins")
            else: # comp choice = scissor
                    print("User wins")
 
elif user_choice == "Paper":
                 if comp_choice == "Rock":
                    print("User Wins")
                 else: # comp choice = scissor
                    print("Computer wins")

elif user_choice == "Scissor":
                  if comp_choice == "Rock":
                     print("Computer wins")
                  else: # comp  = paper
                     print("User wins")