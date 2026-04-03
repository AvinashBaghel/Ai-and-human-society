import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Sample dataset (AI investment vs Jobs)
data = {
    "AI_Investment": [10, 20, 30, 40, 50],
    "Jobs": [100, 95, 85, 70, 60]
}

df = pd.DataFrame(data)

X = df[["AI_Investment"]]
y = df["Jobs"]

model = LinearRegression()
model.fit(X, y)

# Prediction
pred = model.predict(X)

# Plot
plt.scatter(X, y)
plt.plot(X, pred)
plt.xlabel("AI Investment")
plt.ylabel("Jobs")
plt.title("AI Impact on Jobs")
plt.show()