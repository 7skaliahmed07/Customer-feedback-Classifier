import pandas as pd


def load_feedback(file_path):

    df = pd.read_csv(file_path)

    print(f"Total records loaded: {len(df)}")

    return df


def clean_feedback(df):

    df = df.dropna(subset=["feedback"]).copy()

    df["feedback"] = (
        df["feedback"]
        .astype(str)
        .str.strip()
    )

    df = df[df["feedback"] != ""]

    return df