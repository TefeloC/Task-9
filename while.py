total = 0
user_input = int(input("please enter number(-1 to exit):"))

while user_input != -1 :
    total += user_input
    user_input = int(input("please enter a number(-1 to exit):"))
if user_input == -1 : 
    print(total)

