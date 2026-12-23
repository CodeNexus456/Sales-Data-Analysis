# list = [25 , 27 , 87 , 78]
# # insert
# list.insert(1,38)
# print(list)
# # sort
# list.sort()
# print(list)

# # updating the list
# list[3] = 20
# print(list)
# # find index
# print(list.index(87))


# marks = [90,78,93,79,87]
# sum = sum(marks)
# count = len(marks)

# avg = sum / count
# print(avg)


# print(abs(-60))


# list = [23,67,92,13,89]
# print(max(list))
# print(min(list))

# count = len(list)
# sum = sum(list)
# avg = sum/count
# print(avg)


# tuple (immutable)

# a = (1,2,3,4,7,8)
# a = a + (5,6)
# print(a)

a = (1, 2, 3, 4, 7, 8)
 
b = list(a)   
b.insert(4, 5)
b.insert(5, 6)

a = tuple(b)
print(a)