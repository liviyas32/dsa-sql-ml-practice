"""
2877. Create a DataFrame from List · Easy · 00-dataframe-basics · Pandas
https://leetcode.com/problems/create-a-dataframe-from-list/
Task: Convert a 2D list of [student_id, age] rows into a DataFrame with named columns.
Idea: Pass the nested list directly to pd.DataFrame(data, columns=[...]).
Complexity: O(n) time, O(n) space (n = number of rows).
Gotchas: Passing columns=[...] explicitly also works when student_data is empty (returns shape (0, 2)); use built-in list[...] outside LeetCode since List requires typing.List.
"""

import pandas as pd


def createDataframe(student_data: list[list[int]]) -> pd.DataFrame:
    column_names = ["student_id", "age"]
    result = pd.DataFrame(student_data, columns=column_names)
    return result


if __name__ == "__main__":
    df = createDataframe([[1, 15], [2, 11], [3, 11], [4, 20]])
    assert list(df.columns) == ["student_id", "age"]
    assert df.shape == (4, 2)
    assert createDataframe([]).shape == (0, 2)
    print("ok")
