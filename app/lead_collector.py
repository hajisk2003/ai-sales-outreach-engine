import pandas as pd

def load_leads():

    data = pd.read_csv("leads.csv")

    return data.to_dict(orient="records")