class Solution:
    def convert(s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s

        # Initialize the 2D array
        rows = [''] * numRows

        # Traverse through the string and fill the 2D array
        index, step = 0, 1
        for char in s:
            rows[index] += char
            if index == 0:
                step = 1
            elif index == numRows - 1:
                step = -1
            index += step

        # Concatenate the rows to form the converted string
        converted_string = ''.join(rows)
        return converted_string
