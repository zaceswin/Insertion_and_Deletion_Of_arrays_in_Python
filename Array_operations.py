# Array operations: insertion and deletion

# function to insert an element into array
def insert_element(arr, element, position):
    # shift elements to the right
    arr.append(0)   # increase size of array

    for i in range(len(arr) - 1, position, -1):
        arr[i] = arr[i - 1]

    arr[position] = element
    return arr


# function to delete an element from array
def delete_element(arr, position):
    if position >= len(arr):
        print("Invalid position")
        return arr

    # shift elements to the left
    for i in range(position, len(arr) - 1):
        arr[i] = arr[i + 1]

    arr.pop()   # remove last duplicate element
    return arr


# main program
array = [10, 20, 30, 40, 50]

print("Original array:", array)

# insertion
pos_insert = int(input("Enter position to insert: "))
value = int(input("Enter value to insert: "))

array = insert_element(array, value, pos_insert)
print("Array after insertion:", array)

# deletion
pos_delete = int(input("Enter position to delete: "))

array = delete_element(array, pos_delete)
print("Array after deletion:", array)
