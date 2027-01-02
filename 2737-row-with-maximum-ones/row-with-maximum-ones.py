class Solution:
    def rowAndMaximumOnes(self, mat: List[List[int]]) -> List[int]:
        n=len(mat)
        m=len(mat[0])
        index=0
        maxi=0
        for i in range(n):
            count=0
            for j in range(m):
                if mat[i][j]==1:
                    count+=1
            if count>maxi:
                maxi=count
                index=i
        return [index,maxi]