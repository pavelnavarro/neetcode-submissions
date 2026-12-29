class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        p1 = 0
        p2 = 0
        while p1<len(word) and p2<len(abbr):
            #has no leading 0:
            if (p2 == 0 and abbr[p2]=="0") or (p2>0 and abbr[p2] == "0" and abbr[p2-1].isalpha()):
                return False
            #extract number
            num = ""
            if abbr[p2].isdigit():
                while p2<len(abbr) and abbr[p2].isdigit():
                    num+=abbr[p2]
                    p2+=1
                p1+=int(num)
            else:
                if word[p1]!=abbr[p2]:
                    return False
                p2+=1
                p1+=1
        
        if p1==len(word) and p2==len(abbr):
            return True
        return False




        