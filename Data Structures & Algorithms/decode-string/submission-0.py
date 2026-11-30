class Solution:
    def decodeString(self, s: str) -> str:
        # push everything except ] to stack
        # pop everything until [
        # generate the string * count then push back
        # return whole stack as a joined string
        # O(nN)|O(n + N), n=length of input, N=length of output
        
        stack = []

        for c in s:
            if c != ']':
                stack.append(c)
            else:
                tmp = ''
                while stack and stack[-1] != '[':
                    tmp = stack.pop() + tmp
                stack.pop() #remove the [

                count = ''
                while stack and stack[-1].isdigit():
                    count = stack.pop() + count
                stack.append(int(count) * tmp)

        return ''.join(stack)
        
