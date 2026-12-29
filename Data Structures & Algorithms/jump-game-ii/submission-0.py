class Solution:
    def jump(self, nums: List[int]) -> int:
        nums.pop()
        n = len(nums)
        count = 0

        if not nums:
            return 0

        beg = 0
        while beg < n and nums[beg] != 0:
            count += 1
            end = beg + nums[beg]

            if end >= n:
                return count

            best_jump = float('-inf')
            best_jump_index = float('-inf')
            for beg_next_jump_index in range(beg + 1, end + 1):
                curr_distance = beg_next_jump_index + nums[beg_next_jump_index]

                if curr_distance >= best_jump:
                    best_jump = curr_distance
                    best_jump_index = beg_next_jump_index

            beg = best_jump_index
            

        return -1
