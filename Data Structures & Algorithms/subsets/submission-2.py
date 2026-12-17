class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        

        current, subsets = [], []




        def helper(i,n,current,subsets):

            
            if i>=n:
                subsets.append(current.copy())
                return

            
            current.append(nums[i])
            
            helper(i+1,n,current,subsets)

            current.pop()
            
            helper(i+1,n,current,subsets)
        

        helper(0,len(nums),current,subsets)
        return subsets



