import pandas as pd


def convert_to_csv(data):

    df = pd.DataFrame(data)

    return df.to_csv(
        index=False
    ).encode("utf-8")