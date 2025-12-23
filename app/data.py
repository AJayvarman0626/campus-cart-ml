import pandas as pd

def get_training_data():
    data = {
        "semester": [1, 2, 3, 4, 5, 6],
        "regulation": [2018, 2018, 2021, 2021, 2021, 2021],
        "category": [0, 0, 1, 1, 2, 2],
        "recommended": [0, 0, 1, 1, 2, 2]
    }
    return pd.DataFrame(data)
