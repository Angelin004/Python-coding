import pandas as pd
import json

with open('nested_complex task.json', 'r') as file:
    data = json.load(file)

df = pd.json_normalize(data['employees'])
df = df.drop(columns=['info.age', 'location.city'])

print(df)