class Solution(object):
    def maxTurbulenceSize(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        n=len(arr)
        if n<2:
            return n
        left=0
        max_len=1
        for right in range(1,n):
            if arr[right-1] == arr[right]:
                left=right
            elif right > 1 and (
                (arr[right-2]<arr[right-1]<arr[right]) or 
                (arr[right-2]>arr[right-1]>arr[right])
            ):
                left=right-1
            max_len=max(max_len,right-left+1)
        return max_len