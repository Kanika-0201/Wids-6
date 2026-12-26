class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
      incoming = [0]*(n+1)
      outgoing = [0]*(n+1)
      for i in range(len(trust)):
        outgoing[trust[i][0]] += 1
        incoming[trust[i][1]] += 1  
      for i in range(1,(n+1)):
        if outgoing[i] == 0 and incoming[i] == n-1:
            return i
      return -1
