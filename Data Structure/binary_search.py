#binary search

li = [10, 20, 30, 40, 50, 60, 70, 80, 90]
start = 0
end = len(li) - 1

target = int(input("Enter the target element: "))

while start <= end:
    mid = (start + end) // 2

    if li[mid] == target:
        print(f'Element found at index {mid}')
        break
    elif li[mid] > target:
        end = mid - 1
    else:
        start = mid + 1