class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]*(len(temperatures))
        stack = []
        for n in range(len(temperatures)):
            curr_temp = temperatures[n]
            curr_index = (curr_temp,n)
            
            while stack and curr_index[0] > stack[-1][0]:
                temp,index = stack.pop()
                result[index] = n - index
            stack.append(curr_index)
        return result
