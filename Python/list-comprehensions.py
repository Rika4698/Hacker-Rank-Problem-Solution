if __name__ == '__main__':
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())
    
    result = [
        [i,j,k]
        for i in range(x + 1)
        for j in range(y + 1)
        for k in range(z + 1)
        if i + j + k != n
    ]
    print(result)

# input()	User input নেয়
# int()	Integer-এ convert করে
# range()	Number sequence তৈরি করে
# x + 1	x পর্যন্ত value পাওয়ার জন্য
# !=	Not equal
# []	List তৈরি করে
# for	Loop চালায়
# if	Condition check করে