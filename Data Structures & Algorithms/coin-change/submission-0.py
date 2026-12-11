class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        

        mem = {}

        def change(coins,amount):

            if amount in mem:
                return mem[amount]

            if amount == 0:
                return 0 

            if min(coins) > amount:
                return math.inf
            
            minimum  = math.inf

            for c in coins:

                minimum = min(minimum,change(coins,amount-c)+1)

            mem[amount] = minimum

            return mem[amount]
        
        res = change(coins,amount)
        if math.inf == change(coins,amount):
            return -1 
        return res