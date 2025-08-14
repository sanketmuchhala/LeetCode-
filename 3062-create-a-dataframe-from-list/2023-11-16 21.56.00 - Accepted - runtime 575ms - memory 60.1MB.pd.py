# import pandas as pd

# def createDataframe(student_data: List[List[int]]) -> pd.DataFrame:
#     return pandas.DataFrame(student_data, columns=['student_id','age'])


import pandas as pd

def createDataframe(student_data: List[List[int]]) -> pd.DataFrame:
    return pandas.DataFrame(student_data, columns = ['student_id','age'])
