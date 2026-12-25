class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        for i in operations:
            if i == "+":
                new = score[len(score)-2] + score[-1]
                score.append(new)
                print("+, appended ", new)
            elif i == "D":
                new = score[-1] * 2
                score.append(new)
                print("D, appended ", new)
            elif i == "C":
                score.pop()
                print("C, popped.")
            else:
                score.append(int(i))
                print("digit, appended ", i)
        total = 0
        for x in score:
            total += x
        return total