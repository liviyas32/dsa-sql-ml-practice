"""
2879. Display the First Three Rows · Easy · 00-dataframe-basics · Pandas
https://leetcode.com/problems/display-the-first-three-rows/
Task: Return the first 3 rows of the employees DataFrame.
Idea: Use employees.head(3) (equivalent to positional slice employees.iloc[:3]).
Complexity: O(1) time (slice/view of 3 rows), O(1) extra space.
Gotchas: Safely returns all available rows if len(employees) < 3; avoid .loc[0:2] since .loc uses index labels (not positions) and is end-inclusive.
"""

import pandas as pd


def selectFirstRows(employees: pd.DataFrame) -> pd.DataFrame:
    return employees.head(3)
  # return employees.iloc[0:3] 
  # return employees.loc[0:2]


if __name__ == "__main__":
    df = pd.DataFrame({"employee_id": [1, 2, 3, 4, 5], "name": ["A", "B", "C", "D", "E"]})
    assert len(selectFirstRows(df)) == 3
    assert list(selectFirstRows(df)["employee_id"]) == [1, 2, 3]
    assert len(selectFirstRows(df.head(2))) == 2
    print("ok")
