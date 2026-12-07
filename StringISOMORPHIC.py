def isIsomorphic(s: str, t: str):
        map1 = []
        map2 = []
        for idx in s:
            map1.append(s.index(idx))
        for idx in t:
            map2.append(t.index(idx))
        if map1 == map2:
            return True
        return False

s="egg"
t="add"
print("is this isIsomorphic = ",isIsomorphic(s,t))
        