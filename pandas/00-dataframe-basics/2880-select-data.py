"""
2880. Select Data · Easy · 00-dataframe-basics · Pandas
https://leetcode.com/problems/select-data/
Task: Select the name and age of the student with student_id == 101.
Idea: Filter rows with a boolean mask on student_id == 101 and project columns ["name", "age"].
Complexity: O(n) time, O(k) space (k = matching rows).
Gotchas: Prefer single-step students.loc[students["student_id"] == 101, ["name", "age"]] over chained indexing to avoid an extra copy and SettingWithCopyWarning on assignment.
"""

import pandas as pd


def selectData(students: pd.DataFrame) -> pd.DataFrame:
    return students[students["student_id"] == 101][["name", "age"]]


if __name__ == "__main__":
    df = pd.DataFrame({
        "student_id": [101, 53, 128],
        "name": ["Ulysses", "William", "Henry"],
        "age": [13, 10, 6],
    })
    out = selectData(df)
    assert list(out.columns) == ["name", "age"]
    assert out.iloc[0].to_dict() == {"name": "Ulysses", "age": 13}
    assert len(selectData(df[df["student_id"] != 101])) == 0
    print("ok")
