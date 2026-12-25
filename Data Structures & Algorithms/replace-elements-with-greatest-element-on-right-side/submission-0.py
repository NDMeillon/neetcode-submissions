class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        highest = arr[len(arr)-1]
        for i in range(len(arr) - 2, -1, -1):
            current = arr[i]
            arr[i] = highest
            highest = max(highest, current)
        arr[len(arr)-1] = -1
        return arr
            
                