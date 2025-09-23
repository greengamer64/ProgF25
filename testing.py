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
rows = 5
i = 0
while i <= rows - 1:
    j = 0
    while j <= i:
        print(1 + i * 2, end=" ")
        j += 1
    i += 1 
    print("")
