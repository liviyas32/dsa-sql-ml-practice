"""
2878. Get the Size of a DataFrame · Easy · 00-dataframe-basics · Pandas
https://leetcode.com/problems/get-the-size-of-a-dataframe/
Task: Return the number of rows and columns of a DataFrame as [rows, cols].
Idea: Read the .shape tuple (or len(df) and len(df.columns)) and return as a list.
Complexity: O(1) time, O(1) space.
Gotchas: df.shape returns a tuple (cast/pack into a list); df.size returns total cells (rows * cols), not dimensions.
"""

import pandas as pd


def getDataframeSize(players: pd.DataFrame) -> list[int]:
    rows, columns = players.shape
    return [rows, columns]


def getDataframeSize_len(players: pd.DataFrame) -> list[int]:
    rows = len(players)
    columns = len(players.columns)
    return [rows, columns]


if __name__ == "__main__":
    df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})
    empty = pd.DataFrame(columns=["a", "b"])
    for fn in (getDataframeSize, getDataframeSize_len):
        assert fn(df) == [3, 2]
        assert fn(empty) == [0, 2]
    print("ok")
