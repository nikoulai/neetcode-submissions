class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        total = [1]
        rev_total = [1]
        t = 1
        for i in range(len(nums)):

            t *= nums[i]
            total.append(t)
        
        t = 1
        for j in range(len(nums)-1,-1,-1):

            t *= nums[j]
            rev_total.append(t)

        # rev_total.reverse()
        #[1,1,2,8,48]
        #[1,6,24,48,48]
        # print(total)
        # print(rev_total)
        res = []
        for i in range(len(nums)):


            res.append(total[i]*rev_total[len(nums)-1-i])
        return res


            

        # if len(nums) < 2:
        #     return [0]

        
        # mem = {}


        # def calculate(i,j):

        #     if i == j:
        #         return nums[i]

        #     if (i,j) in mem:
        #         return mem[(i,j)]


        #     mid = i + (j-i)//2

        #     res1 = mem[(i,mid)] if (i,mid) in mem else calculate(i,mid)
        #     res2 = mem[(mid+1,j)] if (mid+1,j) in mem else calculate(mid+1,j)
            

        #     mem[(i,mid)] = res1
        #     mem[(mid+1,j)] = res2

        #     res = res1*res2

        #     mem[(i,j)] = res

        #     return res 


        # res_arr = []

        # for i in range(len(nums)):

        #     res1 = calculate(0,i-1) if i > 0 else 1
        #     res2 = calculate(i+1,len(nums)-1) if i < len(nums)-1 else 1

        #     res_arr.append(res1*res2)
        
        # return res_arr





