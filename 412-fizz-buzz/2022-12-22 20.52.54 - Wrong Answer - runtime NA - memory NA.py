class Solution(object):
    def fizzBuzz(self, n):
        arr = []
        for i in range(1,n):
            if i%3 == 0 and i%5 == 0:
                arr.append('FizzBuzz')
            elif i%3 == 0:
                arr.append('Fizz')
            elif i%5 == 0:
                arr.append('Buzz')
            else:
                arr.append(i)
        return arr