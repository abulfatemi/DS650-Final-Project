

import base64
import io
import pandas as pd


def read_uploaded_file(contents):

    content_type, content_string = contents.split(",")
    decoded = base64.b64decode(content_string)
    text = decoded.decode("utf-8")

  
    first_line = text.split("\n")[0]
    if ";" in first_line:
        df = pd.read_csv(io.StringIO(text), sep=";")
    else:
        df = pd.read_csv(io.StringIO(text))
    return df


def clean_data(df):
    # Remove rows with missing values
    df = df.dropna()

    # subscribed: 1 if the customer said yes, 0 if no
    df["subscribed"] = df["y"].map({"yes": 1, "no": 0})

    months = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
              "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12}
    df["month_num"] = df["month"].map(months)

    # age_bin: 5-year age group
    df["age_bin"] = (df["age"] // 5) * 5

  
    columns = ["age", "age_bin", "job", "marital", "education", "contact",
               "campaign", "poutcome", "month_num", "subscribed"]
    df = df[columns]
    return df
