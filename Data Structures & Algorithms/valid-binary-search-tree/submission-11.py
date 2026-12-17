# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:




        def validate(root,mini,maxi):

            if root is None:
                return True
            

            res = True
            if root.left:
                res = res and root.left.val < root.val and root.left.val > mini and validate(root.left,mini,root.val)
            
            print(res)
            if root.right:
                res = res and root.right.val > root.val and root.right.val < maxi and validate(root.right,root.val,maxi)

            print(res)
            return res
        


        return validate(root,-math.inf,math.inf)