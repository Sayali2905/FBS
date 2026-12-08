# n = int(input('Enter the no of elements: '))
# list = []

# for element in range(n):
#     element = int(input(f'Enter element: '))
#     list.append(element)
#     element += 1

# print(list)




n = int(input('Enter the no of elements: '))
# list = [0]*n
list = []

for i in range(0,n):
    element = int(input(f'Enter element{i + 1}: '))
    # list[i] = element
    list = list + [element]

print(list)