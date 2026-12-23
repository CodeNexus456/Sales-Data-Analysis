import pandas as pd 
# marks = pd.Series([80,90,79,90])
# print(marks)

data = {
  'name' : ['rahul','Suraj','Shivam'],
  'marks' : [80, 90, 87]
}
df = pd.DataFrame(data)
print(df)
print(df.tail())