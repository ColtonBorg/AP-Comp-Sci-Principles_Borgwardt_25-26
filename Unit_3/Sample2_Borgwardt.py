x = "y"
while(x=="y"):
    y = int(input("give me a number! >> "))
    print("Your number is " + str(y))
    if(y==42):
        print('thats the answer to everything!')
    print()
    x = input("would you like to enter another number? (y/n) >> ")
    if(x!="y"):
        print('you are stupid')