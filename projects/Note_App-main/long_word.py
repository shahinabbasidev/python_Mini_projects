# modules and global variabel


# get user input function
def get_user_input():
     
    user_input = input("Enter your statment: ")
    x = max(map(len,user_input.split()))
    xs = [word for word in user_input.split() if len(word) == x]
    return xs
   

print(get_user_input())
