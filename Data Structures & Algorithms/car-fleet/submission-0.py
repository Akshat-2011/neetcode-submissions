class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_list = []
        for n in range(len(speed)):
            sorted_list.append((position[n],speed[n]))
        sorted_list.sort(key = lambda x: x[0], reverse = True)
        stack = []
        stack.append(sorted_list[0])
        for n in range(1,len(speed)):
            
            stack.append(sorted_list[n])
            curr_time = float(target - sorted_list[n][0]) / sorted_list[n][1]
            prev_time = float(target - stack[-2][0]) / stack[-2][1]
            if curr_time <= prev_time :
                stack.pop()
        return len(stack)


        