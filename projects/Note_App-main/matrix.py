# moudules and global variebles
import numpy as np

# get user input function
def get_user_matrix():

    data = []
    for i in range(3):
         row = []
         for j in range(3):
              user_input = int(input(f"Enter your matrix[{i+1},{j+1}] :"))
              row.append(user_input)
         data.append(row)

    return np.array(data)
        
    
# calculate rows sum function
def get_row_sum(matrix):
     
     print('/nyour row sum: ')
     row_sum = np.sum(matrix,axis=1)
     for i,s in enumerate(row_sum):
          print(f"Row {i+1}:{s}")

# calculate colume sum function
def get_col_sum(matrix):

     print("/nyour colume sum: ") 
     col_sum = np.sum(matrix,axis=0)
     for j,s in enumerate(col_sum):
          print(f"Colume {j+1}:{s}")


# main function
def main():

    matrix = get_user_matrix()

    print("/nmatrix:")
    print(matrix)
      



# run the application
if __name__ == "__main__":
     main()