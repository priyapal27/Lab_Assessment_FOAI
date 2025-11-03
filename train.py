# train.py
import pickle
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

# load sample data
X, y = load_iris(return_X_y=True)

# train simple model
model = LogisticRegression(max_iter=200)
model.fit(X, y)

# save model
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("✅ Model trained and saved as model.pkl")
