class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack_waiting = []
        output = []
        for i in range(len(temperatures)):
            output.append(0)

        for index, val in enumerate(temperatures):
            if index == 0:
                stack_waiting.append(index)
                continue
            if val>temperatures[stack_waiting[-1]]:
                while len(stack_waiting)>0 and val>temperatures[stack_waiting[-1]]:
                    stack_top_index = stack_waiting.pop()
                    diff = index - stack_top_index
                    output[stack_top_index] = diff
            stack_waiting.append(index)

        return output