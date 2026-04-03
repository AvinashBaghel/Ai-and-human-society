from sklearn.ensemble import RandomForestClassifier

# Example data
# 0 = Low Risk, 1 = High Risk
data = {
    "Repetitive_Task": [1, 1, 0, 0, 1],
    "Creativity": [0, 0, 1, 1, 0],
    "Risk": [1, 1, 0, 0, 1]
}

df = pd.DataFrame(data)

X = df[["Repetitive_Task", "Creativity"]]
y = df["Risk"]

model = RandomForestClassifier()
model.fit(X, y)

# Prediction
prediction = model.predict([[1, 0]])
print("High Automation Risk" if prediction[0] == 1 else "Low Risk")