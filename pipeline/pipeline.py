import sys
import pandas as pd

print('arguments', sys.argv)

# remember this is indexing so argv[1] will be the second in the cmd line pyton pipeline.py 12....the 12 is the argv[1]
# because argv reads the execution line in arguments pipeline.py 12....pipeline.py is at index 0 and 12 is at index 1
month = int(sys.argv[1])

df = pd.DataFrame({"day": [1, 2], "num_passengers": [3, 4]})
df['month']=month
print(df.head())

df.to_parquet(f"output_{month}.parquet")

print(f'HEllo pipeline, month={month}')