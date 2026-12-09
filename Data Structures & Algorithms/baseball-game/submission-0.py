class Solution:
    def calPoints(self, operations: List[str]) -> int:

        scores = []

        for i, op in enumerate(operations):
            try:
                scores.append(int(op))
            except ValueError:
                if op == '+':
                    scores.append(sum(scores[-2:]))
                elif op == 'D':
                    scores.append(2 * scores[-1])
                elif op == 'C':
                    scores.pop()
        
        return sum(scores)


        