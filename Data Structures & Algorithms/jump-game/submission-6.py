class Solution:
    def canJump(self, nums: List[int]) -> bool:
        nums.pop()
        n = len(nums)

        if not nums:
            return True

        beg = 0
        while beg < n:
            if nums[beg] == 0:
                return False

            end = beg + nums[beg]

            if end >= n:
                return True

            best_jump = float('-inf')
            best_jump_index = float('-inf')
            for beg_next_jump_index in range(beg + 1, end + 1):
                curr_distance = beg_next_jump_index + nums[beg_next_jump_index]

                if curr_distance >= best_jump:
                    best_jump = curr_distance
                    best_jump_index = beg_next_jump_index

            beg = best_jump_index

        return False
