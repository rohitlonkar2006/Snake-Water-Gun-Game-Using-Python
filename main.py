import random
   
def game_win(user,computer):
    if user==computer:
        return None
    #Snake vs Water
    if user=="s" and computer=="w":
        return True
    if user=="w" and computer=="s":
        return False

    #Water vs Gun
    if user=="w" and computer=="g":
        return True
    if user=="g" and computer=="w":
        return False

    #Gun vs Snake   
    if user=="g" and computer=="s":
        return True
    if user=="s" and computer=="g":
        return False 
      
rand_num=random.randint(1,3) 
 
print("Computer's Turn Snake(s), Water(w) , Gun(g)")
if rand_num==1:
    computer="s"

elif rand_num==2:
    computer="w"

else:
    computer="g"

user = input("Your Turn Snake(s), Water(w) , Gun(g):").lower()

result=game_win(user,computer)  #Return True if You win,false for loose, None For Draw
print(f"\nUser Choose:{user}")
print(f"\nComputer Choose:{computer}")

if result is None:
    print("Its A Draw...!")

elif(result):
    print("You Win")
else:
    print("Computer Win...!")   