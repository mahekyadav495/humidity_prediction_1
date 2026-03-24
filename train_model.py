import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle
data={
    "temperature": [22,25,28,30,32,35],
    "humidity" : [55,60,65,70,72,75]
}
df=pd.DataFrame(data)
x=df[["temperature"]]
y=df["humidity"]
model=LinearRegression()
model.fit(x,y)
pickle.dump(model,open("model.pkl","wb"))
print("Model trained and saved successfuly")