class Solution:
    def findBuildings(self, heights: List[int]) -> List[int]:
        res = []
        currmax = -1
        for i in range(len(heights)-1,-1,-1):
            if heights[i]>currmax:
                res.append(i)
            currmax = max(currmax,heights[i])
        return sorted(res)

            

        