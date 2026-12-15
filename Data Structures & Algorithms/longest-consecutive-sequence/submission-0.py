class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        numset = set(nums)
        for n in nums:
            if (n-1) not in numset:
                length = 0
                while (n+length) in numset:
                    length += 1
                longest = max(length, longest)
        return longest
        # newnum = sorted(nums)
        # prev = newnum[0]
        # res = []
        # for n in newnum:
        #     if n-prev == 0:
        #         continue
        #     elif n-prev ==1:
                


        return len(newnum)


        
        