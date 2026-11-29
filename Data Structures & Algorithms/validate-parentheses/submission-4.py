class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = { ")" : "(", 
                "}" : "{", 
                "]" : "["}
        
        for char in s :
            if stack and (char == ")" or char == "}" or char == "]") :
                val = stack.pop()
                
                if pairs[char] != val :
                    return False
                
            else :
                stack.append(char)
        
        if stack :
            return False
        else :
            return True
            

        
