
print("Welcome to the Rock, Paper, Scissors game: ")
choice=input("Press Enter to continue or type (help) for rules:\n")



if choice.lower()=="help":
    print("          *********RULES************")
    print("1)           You choose and the computer chooses")
    print("2)           Rock smashes Scissors -> Rock wins")
    print("3)           Scissors cut Paper -> Scissors win")
    print("4)           Paper covers Rock -> Paper wins")
your_choice=input("Enter your choice (rock, paper, scissors): ")
Library=["Rock","Sciaaors","Paper"]
if your_choice.capitalize() not in Library:
       print("Invalid choice ") 
else:  
    Rock="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""
    
    
    Paper="""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

    Scissors="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
    

    if your_choice.capitalize()=="Rock":
      print("you choose :")
      print(Rock)
    elif your_choice.capitalize()=="Paper":
       print("you choose :")
       print(Paper)  
    else:
       print("you choose :")
       print(Scissors)   

    
    import random
    
    com_choice=random.choice(Library)
    if com_choice.capitalize()==Library[0]:
       print("computer choose:")
       print(Rock)
    elif com_choice.capitalize()==Library[2]:

        print("computer choose:")
        print(Paper)
    elif com_choice.capitalize()==Library[1]:
       print("computer choose:")
       print(Scissors)   

    if your_choice.capitalize()=="Rock" and com_choice.capitalize()==Library[1]:
       print("You win! rock beats scissors")  
    elif your_choice.capitalize()=="Paper" and com_choice.capitalize()==Library[0]:
       print("You win! paper beats rock")  
       
    elif your_choice.capitalize()=="Scissors" and com_choice.capitalize()==Library[2]:
       print("You win! Scissors beats Paper") 


    elif your_choice.capitalize()=="Scissors" and com_choice.capitalize()==Library[0]:
       print("You lost! rock beats scissors")
    elif your_choice.capitalize()=="Rock" and com_choice.capitalize()==Library[2]:
       print("You lost! paper beats rock")
    elif your_choice.capitalize()=="Paper" and com_choice.capitalize()==Library[1] :
       print("You lost! Scissors beats Paper ")
    else:
       print("No win and No lost You are equal")   
          
       


          

    















   
   

  











    



