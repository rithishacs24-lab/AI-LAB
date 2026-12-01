
arr = [1, 2, 9, 8, 6, 6, 4, 5, 6, 8, 52, 6, 4, 6, 8, 5, 4, 5, 10, 6, 7, 6]

print("Array is", arr)

ele = int(input("Enter element to search: "))

for i in range(len(arr)):
    if arr[i] == ele:
        print(ele, "found at index", i)
        break
else:
    print(ele, "not found in array")
