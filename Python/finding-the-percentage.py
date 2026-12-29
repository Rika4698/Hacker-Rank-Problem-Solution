if __name__ == '__main__':
    n = int(input())
    student_marks = {}
    for _ in range(n):
        name, *line = input().split()
        scores = list(map(float, line))
        student_marks[name] = scores
    query_name = input()
    
    mark = student_marks[query_name]
    average = sum(mark) / len(mark)
    print(f"{average:.2f}")

    


#     input().split()  এটি input-কে space অনুযায়ী ভাগ করে একটি list তৈরি করবে

#     - name প্রথম value গ্রহণ করবে।
# - *line বাকি সব value একটি list হিসেবে গ্রহণ করবে।

#     কারণ student-এর নাম একটি, কিন্তু marks একাধিক হতে পারে। তাই বাকি সব value একসঙ্গে line-এ রাখার জন্য * ব্যবহার করা হয়েছে।

#     1. map()

# একটি function list-এর প্রতিটি element-এর ওপর apply করে।

# 2. float()

# String number-কে decimal number-এ convert করে।

# 3. list()

# map() থেকে পাওয়া values-কে list-এ convert করে।

# - f = formatted string
# - {average} = variable-এর value
# - :.2f = decimal-এর পরে ঠিক 2টি digit দেখাবে।