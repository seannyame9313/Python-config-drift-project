import pandas as pd
import json
with open("baseline.json") as f:
    data = json.load(f)


with open("baseline.json") as datafile:
    data = json.load(datafile)
dataframe = pd.DataFrame(data)