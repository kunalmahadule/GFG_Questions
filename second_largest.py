# Second largest problem

class Solution:
    # used approach set + sorted
    def getSecondLargest(self, arr):
        
        # this will remove duplicates from list
        arr = list(set(arr))
        
        if len(arr) < 2:
            return -1
        
        else:
            arr = sorted(arr)
            return arr[-2]

