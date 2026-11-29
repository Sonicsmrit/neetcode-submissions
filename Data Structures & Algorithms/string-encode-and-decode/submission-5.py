class Solution:

    def encode(self, strs: List[str]) -> str:
        output = []

        for i in strs:
            length = len(i)
            output.append(f"{length}?{i}")

        return "".join(output)
        
            

    def decode(self, s: str) -> List[str]:
        res = []
        
        i = 0

        while i < len(s):
            j = i

            while s[j] != "?":
        
                j+=1

            num = int(s[i:j])

            res.append(s[j+1:j+1+num])

            i = j + num + 1

            
        return res

            
            

