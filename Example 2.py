# # First element to occur k times
# A = [7, 1, 4, 3, 7, 4, 8, 7, 1]
# # A.count(4)
# N = len(A)
# K = 2
# c = 0
# d = []
# for x in range(N):
#     c = A.count(A[x])
#     d.append(c)

# print(d)
# # suggestion: checkout algo on net

# A = [7, 1, 4, 3, 7, 4, 8, 7, 1]
def firstElement(arr, n, k):
    for i in arr:
        count = 0
        for j in arr:
            if i == j:
                count = count + 1
        if count == k:
            return i

    # no element occurs k times
    return -1

    # return -1


A = [7, 1, 4, 3, 7, 4, 8, 7, 1]
n = len(A)
k = 2
p = firstElement(A, n, k)
print(p)