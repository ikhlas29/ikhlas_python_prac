# a=1
# b=2

# c=a
# a=b
# b=c
# print("a=",a,"b=", b)


# word="Ikhlas"
# print(word[::-1])


# word="python"#####################
# vowls= ["a","e","i","o"]
# count = int 
# for ch in vowls:
#     if ch in word:
#         print("no of vowls is", count)


# num = [3,9,5,2]
# largest_num= max(num)
# print(largest_num)


# lst=[1, 2, 2, 3, 4, 4, 5]
# new_lst=set(lst)
# print(new_lst)


# lst=[1,2,3]
# newlst=tuple(lst)
# print(newlst)


# t=(4,5,6)
# indx=t.index(5)
# print(indx)


# key=["a","b"]
# val=[1,2]
# dic=dict(zip(key,val))
# print(dic)


# sentence = "hello world hello"
# words = sentence.split()
# frequency = {}

# for word in words:
#     if word in frequency:
#        frequency[word]= frequency[word] + 1
#     else:
#         frequency[word]=1

# print(frequency)


# fruit=["apple", "banana", "orange"]
# with open("example.txt", "w") as file:
#     for fr in fruit:
#         file.write(fr)

# with open("example.txt", "r") as file:
#     for items in fruit:
#      print(items.strip())


# def sum_val(a,b):
#     return a+b
# print(sum_val(2,3))


# def name_up(name):
#     return name.upper()
# print(name_up("ikhlas"))


# def even_odd(num):
#     if num % 2==0:
#         return ("num is even")
#     else:
#         return ("num is odd")
# print(even_odd(7))

# def num_avg(lst):
#     return sum(lst)/len(lst)
# print(num_avg([1, 2, 3, 4]))

# with open("text.txt", "w") as file:
#     file.write("Hello World!")

# with open("example.txt", "r") as file:
#     content = file.read()
#     print(content)

# fruit=["aaple", "banana", "cherry"]
# with open("fr_file.txt", "w") as file:
#     for fr in fruit:
#         file.write(fr + "\n")


# with open("text.txt", "r") as file:
#     lines=file.readlines()
#     print("Lines in file =", len(lines))

# nums=[1, 2, 3, 4, 5, 6]
# for n in nums:
#     if n % 2 == 0:
#         print(n)

# tup= (1,2,3,2,4,2)
# print(tup.count(2))

# num= -5
# if num > 0:
#     print("Positive")
# elif num < 0:
#     print("Negative")
# elif num == 0:
#     print("Zero")

# num=[1,2,2,3,4,4]
# new=set(num)
# print(new)


# scores={"Math":40, "English":75, "Science":60}
# for subject in scores:
#     if scores[subject] > 50:
#         print(subject)


# def square(n):
#     return n*n
# print(square(4))

# with open("example.txt","w") as file:
#     file.write("My name is Ikhlas")
# with open("example.txt","r") as file:
#     print(file.read())

# word="python"
# if word[0].isupper():
#     print("Word start with capital letter")
# else:
#     print("Word start with small letter")

# text="Hello"
# for ch in text:
#     print(ch)

lst=[1,2,3,2,1]
if lst == lst[::-1]:
    print("list is palindrom")
else:
    print("list is not palindrom")