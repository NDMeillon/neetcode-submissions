class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        end = len(students)
        count = end + 1
        while count != 0:
            if not students:
                return 0
            if students[0] == sandwiches[0]:
                students.pop(0)
                sandwiches.pop(0)
                count = end
            else:
                temp = students.pop(0)
                students.append(temp)
                count -= 1
        return len(students)