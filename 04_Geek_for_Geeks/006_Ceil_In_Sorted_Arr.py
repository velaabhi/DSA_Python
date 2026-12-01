"""
Given a sorted array arr[] (which may contain duplicate elements) and an integer x, find the 0-based index of the first element greater than or equal to x. This element is called the ceil of x.

If no such element exists, return -1.

Note: If multiple occurrences of the ceil exist, return the index of its first occurrence.

Examples:

Input: arr[] = [1, 2, 8, 10, 11, 12, 19], x = 5
Output: 2
Explanation: Smallest number greater than 5 is 8, whose index is 2.
"""

arr = [1, 2, 8, 10, 11, 12, 19]
x = 5

def findCeil(arr, x):

    low = 0
    high = len(arr) - 1
    ans = -1

    while low <= high:
        mid = (low+high)//2

        if arr[mid] < x:
            low = mid+1
        else:
            high = mid - 1
            ans = mid
    return ans

print(findCeil(arr,x))