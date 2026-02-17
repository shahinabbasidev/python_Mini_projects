# import and global variables
import random

MAX_NUM = 10
MIN_NUM = 1
max_guess_count = 3

# genarate a random number
def genarate_rand_num():
    return random.randint( MIN_NUM,MAX_NUM)


# get user input as guess
def get_user_input():
    print(f"You should choose be between {MIN_NUM}_{MAX_NUM}")

    while True:

        try:
            user_input = int(input("Enter yor guess : "))
        except ValueError:
            print("Error: Enter a validnumber!")
        else:
            return user_input


# check guesses number
def check_guesses_num(user_input,random_num):
    return user_input == random_num



# main function for running application
def main():
    global max_guess_count

    random_num = genarate_rand_num()
    print(f"random number is {random_num}")

    while max_guess_count > 0 :

        user_input = get_user_input()

        if check_guesses_num(user_input,random_num):
            print("you have guessed right")
            break
        max_guess_count-=1
        print(f"guesses left {max_guess_count}")

    else:
        print("you couldn't guess the number, and ran out of guesses")

if __name__ == "__main__":

    main()

