# li = [1,2,3,4,5,6]

# # using slicing
# rev = li[::-1]
# print(li)
# print(rev)

# # with using second list
# l2 = []

# for i in range(len(li)-1,-1,-1):
#     l2.append(li[i])

# print(li)
# print(l2)


# # without using second list

# i = 0
# j = 5

# while i < j:
#     temp = li[i]
#     li[i] = li[j]
#     li[j] = temp

#     i = i + 1
#     j = j - 1

# print(li)


#without using second list

li = [1,2,3,4,5,6]
left =  0
right = len(li) - 1
print(f'Before Reverse={li}')

while(left < right):
    li[right],li[left] = li[left],li[right]     #multiple assignment

    left += 1
    right -= 1

print(f'After reverse {li}')