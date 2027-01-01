class Solution:
    def decodeString(self, s: str) -> str:
        ans=[]
        stack=[]
        ll=[]
        n=len(s)
        for i in range(n):
            if(s[i]==']'):
                while(stack[-1]!='['):
                    ll.append(stack.pop())
                stack.pop()
                ll.reverse()
                if( stack):
                    print(stack[-1])
                    ll=stack.pop()*ll     
                if(not stack):
                    ans=ans+ll
                    ll=[]
            else:
                stack.append(s[i])
        
        if(stack): ans=ans+stack
        return ''.join(ans)


# obj=Solution()
# s = "3[a]2[bc]"
# print(obj.decodeString(s))
digit=[]

print(int(''.join(digit)))