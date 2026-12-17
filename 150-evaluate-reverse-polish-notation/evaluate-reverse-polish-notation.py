class Solution(object):
    def evalRPN(self, tokens):
        stack = []

        for i in tokens:
            if i == "+":
                a = stack.pop()
                b = stack.pop()
                stack.append(a + b)

            elif i == "-":
                b = stack.pop()
                a = stack.pop()
                stack.append(a - b)

            elif i == "*":
                a = stack.pop()
                b = stack.pop()
                stack.append(a * b)

            elif i == "/":
                a = stack.pop()
                b = stack.pop()
                stack.append(int(float(b) / a))

            else:
                stack.append(int(i))

        return stack.pop()