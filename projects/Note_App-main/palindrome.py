# modules and globale variabels

# get the user input
def get_user_input():

    user_input = input("Enter your word: ")
    return user_input



# check this str is palindrom or not
def is_palindrome():
    
    user_input = get_user_input()
    if user_input == user_input[::-1]:
        print("The string is a palindrome.")
    else:
        print("The string is not a palindrome.")


#  main function for running application
def main():


    while True:

        is_palindrome()

        choice = input("Do you want to check another word? (y/n): ").lower()
        
        if choice != "y":
            print("Program terminated.")
            break



if __name__=="__main__":
    main()







