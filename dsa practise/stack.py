class Solution:
    def calculate(self, s: str) -> int:
        numstack=[]
        opstack=[]
        tokens=list(s)
        print(tokens)
        chars=['+','-','*','/']
        for token in tokens:
            if token in chars:
                opstack.append(token)
            else:
                numstack.append(token)
        
        while(len(numstack)>1):
            n2=int(numstack.pop())
            n1=int(numstack.pop())
            op=opstack.pop()
            if(op=='+'):result=n1+n2
            elif(op=='-'):result=n1-n2
            elif(op=='*'):result=n1*n2
            else:result=n1/n2
            numstack.append(result)
        return numstack.pop()

obj=Solution()
s = "3+2*2"
print(obj.calculate(s))