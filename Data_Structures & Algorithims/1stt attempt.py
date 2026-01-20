def linear_search(list, target):
    """
    Returns the index position of the target if found, else returns 'None'.
    """
    for i in range(0, len(list)):
        if list[i] == target:
            return i
    return None


def verify(index):
    if index is not None:
        print("Target is found at index: ", index)
    else:
        print("Target is not found in the list!")



numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
target = int(input("Enter your target: "))

result = linear_search(numbers, target)
verify(result)
