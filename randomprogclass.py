# make a shape:
# ex: for n = 5:
#   *  
#  ***
# *****
#  ***
#   *

# def star_shape(n):
#     if n % 2 != 0:
#         star = ""
#         space = ""
#         n = int((n / 2) + 1)

#         for i in range(1, n):
#             space = " " * (n - i)
#             star += space + "*" * (2 * i - 1) + "\n"

#         star += "*" * (2 * n - 1) + "\n"

#         for i in range(n, 0, -1):
#             space = " " * (n - i + 1)
#             star += space + "*" * (2 * i - 3) + "\n"

#     else:
#         star = "The number entred must be odd"

#     return star.rstrip()

# print(star_shape(5))

def hollow_star_shape(n):
    if n % 2 != 0:
        star = ""
        space = ""
        n = int((n / 2) + 1)
        
        for i in range(1, n):
            space = " " * (n - i)
            
            if i != 1:
                star += space + "*" + (2 * i - 3) * " " + "*" "\n"
            
            else:
                star = space + "*" + "\n"
        
        star += "*" + " " * (n + i - 2) + "*" + "\n" 

        for i in range(n - 1, 0, -1):
            space = " " * (n - i)
            
            if i != 1:
                star += space + "*" + (2 * i - 3) * " " + "*" "\n"
            
            else:
                star += space + "*"

    else:
        star = "The number entred must be odd"

    return star.rstrip()
print(hollow_star_shape(int(input("Write an integer: "))))

# make a shape:
# ex: for n = 7:
#    **  
#   *  *
#  **  **
# **    **
#  **  **
#   *  *
#    **