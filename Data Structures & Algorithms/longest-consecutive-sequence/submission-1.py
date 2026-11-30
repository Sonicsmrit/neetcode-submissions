class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        val = list(set(nums))
        val.sort()

        if val == []:
            return 0

        streek= {"Current":1, "Highest":1}

        for i in range(len(val)):

            if i == 0:
                continue

            if val[i] - val[i-1] == 1:
                streek["Current"] += 1
            
            if streek["Current"] >= streek["Highest"]:
                streek["Highest"] = streek["Current"]
            
            if val[i] - val[i-1] != 1:
                streek["Current"] = 1
        


        
            
        return streek["Highest"]


        