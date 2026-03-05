import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle

df = pd.read_csv("data/railway_data.csv")

df = pd.get_dummies(df, columns=["route"])

X = df.drop(["train_id","date","passenger_count"], axis=1)
y = df["passenger_count"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2)

model = RandomForestRegressor()

model.fit(X_train,y_train)

pickle.dump(model, open("model/demand_model.pkl","wb"))

print("Model trained!")