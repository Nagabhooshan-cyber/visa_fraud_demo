# trainer/create_dummy_model.py
import joblib, os
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import make_classification

X, y = make_classification(n_samples=500, n_features=6, n_informative=4, random_state=42)
clf = RandomForestClassifier(n_estimators=50, random_state=42)
clf.fit(X, y)
os.makedirs(os.path.join(os.path.dirname(__file__), "..", "api"), exist_ok=True)
joblib.dump(clf, os.path.join(os.path.dirname(__file__), "..", "api", "model.joblib"))
print("Dummy model saved to api/model.joblib")
