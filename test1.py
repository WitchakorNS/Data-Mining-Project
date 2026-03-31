import pandas as pd
def test_create_dataframe():
    data = {'Name': ['Alice', 'Bob', 'Charlie'],
            'Age': [25, 30, 35],
            'City': ['New York', 'Los Angeles', 'Chicago']}
    df = pd.DataFrame(data)
    assert df.shape == (3, 3)
    assert list(df.columns) == ['Name', 'Age', 'City']
    assert df['Age'].tolist() == [25, 30, 35]
    assert df['City'][1] == 'Los Angeles'

if __name__ == "__main__":
    test_create_dataframe()
    print("All tests passed.")