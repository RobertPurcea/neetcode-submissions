class Solution:
    def carFleet(self, target: int, pos: List[int], sp: List[int]) -> int:
        cars = sorted(zip(pos, sp), reverse=True)

        stack = []
        for position, speed in cars:
            time_to_dest = (target - position) / speed

            if stack and (time_to_dest <= stack[-1]):
                continue

            stack.append(time_to_dest)

        return len(stack)