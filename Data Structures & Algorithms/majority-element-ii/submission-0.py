
import collections

class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        k, n = 3, len(nums)
        cnts = collections.defaultdict(int)

        for i in nums:
            cnts[i] += 1

            if len(cnts) == k:
                for j in list(cnts.keys()):
                    cnts[j] -= 1
                    if cnts[j] == 0:
                        del cnts[j]

        # Reset counts
        for i in cnts:
            cnts[i] = 0

        # Count actual occurrences
        for i in nums:
            if i in cnts:
                cnts[i] += 1

        # Find majority elements
        result = []
        for i in cnts:
            if cnts[i] > n // k:
                result.append(i)

        return result
