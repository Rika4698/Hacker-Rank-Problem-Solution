if __name__ == '__main__':
    n = int(input())
    for i in range(1, n+1):
        print(i, end="")


#  Why n + 1?

# Because the ending value of range() is not included.

# For example:
# range(1, 4)


# produces: 1 2 3

# So if n = 3:
# range(1, n + 1)


# becomes: range(1, 4)


# which gives:
# 1
# 2
# 3

# 4. Use a for loop
# We can write: for i in range(1, n + 1):


# This means: Start from 1 and continue until n.

# For n = 3:
# for i in range(1, 4):


# The loop runs 3 times:
# i = 1
# i = 2
# i = 3


# Normally:
# print(i) adds a new line after printing.

# For example:
# for i in range(1, 4):    print(i)


# Output:
# 1
# 2
# 3

# But we need:
# 123

# So we use:
# print(i, end="")


# What does end="" mean?
# Normally print() uses a newline as the ending:
# print(i)


# is basically:
# print(i, end="\n")


# \n means new line.

# But:
# print(i, end="")


# means: After printing i, don't add anything.

# So:
# print(1, end="")print(2, end="")print(3, end="")


# produces:
# 123