class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False #because anagrams got equal length
        
        count_dic = {}

        for char in s: #character is key, value is frequency
            count_dic[char] = count_dic.get(char, 0) + 1 #this loop adds tiles

        for char in t: 
            count_dic[char] = count_dic.get(char, 0) - 1 #this loop removes tiles

            if count_dic[char] < 0:
                return False
        return True

        

    
        