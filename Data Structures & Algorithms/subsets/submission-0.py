class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        #goal: enumerate all subsets of nums & return list containing all subsets. No duplicates allowed. 

        #reasoning:
        #1. How to approach problem? We choose whether or not we include every element. 
        #2. How many choices we have for every element before moving on to next element? 2
        #3. Number of choices total to make for all elements: 2^n
        #4. Length of every output: o(n)
        #5. time complexity: o(n*2^n)
        

        #implementation:
        #1. build recursive algorithm dfs to add to subset based on decision tree. Return once subset is complete (all decisions have been made).

        result = []
        subset = []

        def dfs(i):
            #base case (if index out of bounds)
            print(i)
            if i > len(nums)-1:
                result.append(subset.copy())
                return

            #choice 1: include current index
            subset.append(nums[i])
            dfs(i+1)

            #choice 2: don't include current index - needs backtrack
            subset.pop()
            dfs(i+1)

        dfs(0)
        return result