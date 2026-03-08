print("hello")
my_list = [1,2,3,4,5]
del my_list [0]
my_list [2:3] = [6,7]
my_list.extend([5,6])
my_list.insert(5,4)
my_list.remove(5)
print(my_list)

for n in my_list:
    print(n)

my_list = [n for n in my_list if n>4]
print(my_list)