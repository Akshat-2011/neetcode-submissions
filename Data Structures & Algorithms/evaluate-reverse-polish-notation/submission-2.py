class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operands = {'+','-','*','/'}
        stack1 = []
        stack2 = []

        for n in range(len(tokens)):
            char = tokens[n]
            if char in operands:
                stack1.append(char)
            else:
                stack2.append(char)
            if len(stack2) < 2 or not stack1:
                continue
            else:
                operator = stack1.pop()
                num2 = int(stack2.pop())
                num1 = int(stack2.pop())
                match operator:
                    case "+":
                        stack2.append(num1 + num2)
                    case "-":
                        stack2.append(num1 - num2)
                    case "*":
                        stack2.append(num1*num2)
                    case "/":
                        stack2.append(num1/num2)
        return int(stack2[-1])

        