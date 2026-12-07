# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        def quick_sort(s,e,pairs):

            if e - s + 1 <= 1:
                return pairs

            pivot = pairs[e]
            p = s

            for i in range(s,e):
                if pairs[i].key < pivot.key:

                    pairs[p], pairs[i] = pairs[i], pairs[p]
                    p+=1 
                

            pairs[e] = pairs[p]
            pairs[p] = pivot
            quick_sort(s,p-1,pairs)
            quick_sort(p+1,e,pairs)
        
        quick_sort(0,len(pairs)-1,pairs)
        return pairs
        

