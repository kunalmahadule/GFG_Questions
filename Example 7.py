# Given an unsorted array and two elements num1 and num2. The task is to count the number of elements occurs between the given elements (excluding num1 and num2). If there are multiple occurrences of num1 and num2, we need to consider leftmost occurrence of num1 and rightmost occurrence of num2.

# Input : Arr[] = {4, 2, 1, 10, 6}
# num1 = 4 and num2 = 6
# Output : 3
# Explanation:
# We have an array [4, 2, 1, 10, 6] and
# num1 = 4 and num2 = 6.
# So, the left most index of num1 is 0 and
# rightmost index of num2 is 4.
# So, the total number of element between
# them is [2, 1, 10] So, function will return
# 3 as an answer.

# This is a function problem. The input is already taken care of by the driver code. You only need to complete
#  the function getCount() that takes an array (arr), sizeOfArray (n), integer num1, integer num2, and return
#  the number of elements between these numbers. The driver code takes care of the printing.

def getCount(arr, n, num1, num2):
    # for i in range(n):
    #     if num1<=i<=num2:
    #         print(i)
    # Comlete the function
    i = arr.index(num1)
    # arr[::-1] it print reverse the string
    j = arr[::-1].index(num2)
    result = n - 2 - i - j
    return max(0, result)


# Lst[ Initial : End : IndexJump ]

arr = [4, 2, 1, 10, 6]
n = len(arr)
num1 = 4
num2 = 6

o = getCount(arr, n, num1, num2)
print(o)

# Input : Arr[] = {4, 2, 1, 10, 6}
# num1 = 4 and num2 = 6
# Output : 3
# Explanation:
# We have an array [4, 2, 1, 10, 6] and
# num1 = 4 and num2 = 6.
# So, the left most index of num1 is 0 and
# rightmost index of num2 is 4.
# So, the total number of element between
# them is [2, 1, 10] So, function will return
# 3 as an answer.


def getCount(arr, n, num1, num2):
    i = arr.index(num1)
    j = arr[::-1].index(num2)

    count = None
    for i in range(n):
        if num1:
            count += 1


arr = [4, 2, 1, 10, 6]
n = len(arr)
num1 = 4
num2 = 6
Y = getCount(arr, n, num1, num2)
print(Y)