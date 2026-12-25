class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        count = -1
        for token in tokens:
            if token == "+":
                new = stack[count] + stack[count-1]
                # print("+,", stack[count-1], "+",stack[count])
                stack.pop(-1)
                count = count - 1
                stack[count] = new
                # print("result is ", new, "count is", count)
            elif token == "-":
                new = stack[count-1] - stack[count]
                # print("-, ", stack[count-1], "-",stack[count])
                stack.pop(-1)
                count = count - 1
                stack[count] = new
                # print("result is ", new, "count is", count)
            elif token == "*":
                new = stack[count] * stack[count-1]
                # print("*, ", stack[count-1], "*",stack[count])
                stack.pop(-1)
                count = count - 1
                stack[count] = new
                # print("result is ", new, "count is", count)
            elif token == "/":
                new = int(stack[count-1] / stack[count])
                # print("division, ", stack[count-1], "/",stack[count])
                stack.pop(-1)
                count = count - 1
                stack[count] = new
                # print("result is ", new, "count is", count)
            else:
                stack.append(int(token))
                count +=1
                # print("Number, added", token,"count is", count)
        return stack[0]
