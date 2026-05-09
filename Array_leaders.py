class Solution:
    
    # This approach will exceed the time limit
    # time taken O(n2)
    # def leaders(self, arr):
    #     leaders = []
        
    #     for i in range(len(arr)):
    #         is_leader = True
            
    #         for j in range(i+1, len(arr)):
                
    #             if arr[j] > arr[i]:
    #                 is_leader = False
    #                 break
            
    #         if is_leader:
    #             leaders.append(arr[i])
            
    #     return leaders
        
    
    # RIGHT → LEFT
    def leaders(self, arr):
        leaders = []
        max_from_right = arr[-1]
        
        # rightmost element is always leader
        leaders.append(max_from_right)
        
        # traverse from right to left
        for i in range(len(arr) - 2, -1, -1):
            
            if arr[i] >= max_from_right:
                
                leaders.append(arr[i])
                
                max_from_right = arr[i]
            
        
        # reverse because we collected from right to left
        leaders.reverse()
    
        return leaders

                
            
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
