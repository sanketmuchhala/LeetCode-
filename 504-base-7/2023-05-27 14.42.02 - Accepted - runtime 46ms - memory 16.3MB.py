class Solution:
    def convertToBase7(self, num: int) -> str:
        base7_num = ''
        # Save sign of number and convert to its absolute value
        sign, num = ('', num) if num >= 0 else ('-', -num)

        # Divide the number repeatedly by 7 until the quotient is 0
        # Examples: https://madformath.com/calculators/basic-math/base-converters/decimal-to-base-7-converter-with-steps/decimal-to-base-7-converter-with-steps
        while True:
            num, remainder = divmod(num, 7)
            base7_num = str(remainder) + base7_num

            if num == 0:
                break            

        return sign + base7_num