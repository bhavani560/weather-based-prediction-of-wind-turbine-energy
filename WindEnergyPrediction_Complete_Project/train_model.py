import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

df = pd.read_csv("dataset.csv")
df = df.dropna()

X = df[['Wind Speed', 'Theoretical Power']]
y = df['Actual Power']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print("R2 Score:", r2_score(y_test, y_pred))

pickle.dump(model, open("model.sav", "wb"))
print("Model saved successfully!")
