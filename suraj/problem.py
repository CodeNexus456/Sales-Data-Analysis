
import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    'Study Hours': [1, 2, 3, 4, 5, 6],
    'Marks': [10, 20, 30, 40, 50, 60]
}

df = pd.DataFrame(data)
print(df)

X = df[['Study Hours']]
Y = df['Marks']

model = LinearRegression()
model.fit(X, Y)

print("Model trained successfully")

new_hours = pd.DataFrame({'Study Hours': [10]})
prediction = model.predict(new_hours)

print("Predicted Marks:", prediction[0])
