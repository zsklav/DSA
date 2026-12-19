class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        # consider token as your stack , and start from left to right in the arr
        n=len(tokens)
        stack=[]
        for i in range(n):
            if tokens[i] in ["*","+","/","-"]:
                first=int(stack.pop())
                second=int(stack.pop())
                if tokens[i]=="+":
                    stack.append(second+first)
                elif tokens[i]=="-":
                    stack.append(second-first)
                elif tokens[i]=="/":
                    stack.append(int(second/first))
                else: 
                    stack.append(int(second*first))
            else:
                stack.append(int(tokens[i]))
        return stack[-1]


        