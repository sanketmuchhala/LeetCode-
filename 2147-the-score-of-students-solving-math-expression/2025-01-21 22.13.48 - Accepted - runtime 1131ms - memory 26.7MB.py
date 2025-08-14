class Solution:
    def scoreOfStudents(self, s: str, answers: List[int]) -> int:

        def computeAnswer(operators) -> int:
            args = []
            ops = []
            for c in s:
                if c.isdigit():
                    args.append(int(c))
                else:
                    p, func = operators[c]
                    while ops and ops[-1][0] >= p:
                        _, f = ops.pop()
                        b = args.pop()
                        a = args.pop()
                        args.append(f(a, b))
                    ops.append((p, func))
                
            while ops:
                _, f = ops.pop()
                b, a = args.pop(), args.pop()
                args.append(f(a,b))

            return args[0]

        plus = lambda a, b: a+b
        times = lambda a, b: a*b

        right = computeAnswer({'+': (0, plus), '*': (1, times)}) 

        @cache
        def allAnswers(l: int, r: int) -> set[int]:
            if l == r:
                return {int(s[l])}
            else:
                return {res for i in range(l+1, r) for a in allAnswers(l,i-1) for b in allAnswers(i+1,r) if (res := a*b if s[i] == '*' else a+b) <= 1000}
                
        valid_arithmetic = allAnswers(0, len(s)-1)

        return sum(5 if ans == right else 2 if ans in valid_arithmetic else 0 for ans in answers)