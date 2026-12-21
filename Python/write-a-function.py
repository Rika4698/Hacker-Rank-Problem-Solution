def is_leap(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False            
    

year = int(input())
print(is_leap(year))


# We will learn these Python concepts:
# 1. Function (def)
# 2. Boolean values (True and False)
# 3. Modulus operator (%)
# 4. Conditional statements (if, elif, else)
# 5. return