class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l1=len(word1)
        l2=len(word2)
        if l1>l2:
            length=l1
        else:
            length=l2
        result=[]
        for i in range(0,length):
            if i<len(word1):
                result.append(word1[i])
            if i<len(word2):
                result.append(word2[i])
        return "".join(result)
word1=""
word2=""
result=Solution()
print(result.mergeAlternately(word1,word2))