class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()

        left, right = 0, len(people) - 1
        count = 0

        while left <= right:
            if left == right:
                count += 1
                break

            if people[right] == limit or (people[right] + people[left] > limit):
                count += 1
                right -= 1
                continue

            if people[right] + people[left] <= limit:
                count += 1
                right -= 1
                left += 1
        
        return count



            





'''
5 1 4 2
max 2 people per boat
max sum weight also per boat

1 2 4 5
1 2 2 3 3

'''
