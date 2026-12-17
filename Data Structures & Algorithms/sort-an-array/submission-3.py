class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        n = len(nums)

        if n == 1:
            return nums

        midpoint = n // 2
        left = self.sortArray(nums[:midpoint])
        right = self.sortArray(nums[midpoint:])

        left_pointer, right_pointer = 0, 0
        result_list = []

        while left_pointer < len(left) or right_pointer < len(right):
            if left_pointer == len(left):
                result_list.append(right[right_pointer])
                right_pointer += 1
            elif right_pointer == len(right):
                result_list.append(left[left_pointer])
                left_pointer += 1
            elif left[left_pointer] <= right[right_pointer]:
                result_list.append(left[left_pointer])
                left_pointer += 1
            else:
                result_list.append(right[right_pointer])
                right_pointer += 1
        
        return result_list


