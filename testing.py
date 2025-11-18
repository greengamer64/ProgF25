# inverted pyramid
# rows = 4
# b = 0
# for i in range(rows + 1, 0, -1):
#     b += 1
#     for j in range(1, i + 1):
#         print(b, end=" ")
#     print("")

# invertd pyramid with increasing numbers from 0
# rows = 5
# for i in range(rows + 1, 1, -1):
#     for j in range(i):
#         print(j, end=" ")
#     print("")

# pyramid with alternating numbers (for loop)
# rows = 5
# for i in range(1, 2 * rows , 2):
#     for j in range(1, i + 1, 2):
#         print(i, end=" ")
#     print("")

# pyramid with alternating numbers (while loop)
# rows = 5
# i = 0
# while i <= rows - 1:
#     j = 0
#     while j <= i:
#         print(1 + i * 2, end=" ")
#         j += 1
#     i += 1 
#     print("")

# def stars(limit):
#     output = ""
#     for i in range(1, limit + 1):
#         output += i * "*" + "\n"
#     return output.rstrip()
# print(stars(5))

# rows = 5
# for i in range(1, rows):
#     for j in range(1, i + 1):
#         print(j, end="")
#     print("")

# stars centered pyramid:

# def pyramid(n):
#     i = 0
#     result = ""
#     for i in range(n):
#         for j in range(n - i - 1):
#             result += " "
#         for k in range(i + 1):
#             result += "*"
#         result += "\n"
#     return result.rstrip()

# print(pyramid(14))

def add_recursive(n):
    if n == 0:
        return 0
    return (n - 1) + add_recursive(n - 1)

print(add_recursive(5))