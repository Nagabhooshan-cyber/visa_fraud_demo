# trainer/train_model.py
import random, joblib, os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score
from api.features import vectorize

def gen_labeled():
    X=[]
    y=[]
    for _ in range(20000):
        amount = abs(random.gauss(50, 80))  # many small, some large
        hour = random.randint(0,23)
        rolling = random.randint(0,20)
        avg = abs(random.gauss(50,40))
        new_merchant = random.choice([0]*8 + [1]*2)
        geo_diff = random.choice([0,100,500,1000])
        feat = [amount,hour,rolling,avg,new_merchant,geo_diff]
        # labeling heuristic: big amount + new merchant or sudden geo diff -> fraud
        label = 1 if (amount>500 and new_merchant==1) or geo_diff>800 or (rolling>10 and amount>200) else 0
        X.append(feat)
        y.append(label)
    return X,y

def main():
    X,y = gen_labeled()
    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2, random_state=42)
    clf = RandomForestClassifier(n_estimators=100, class_weight="balanced", random_state=42, n_jobs=-1)
    clf.fit(X_train, y_train)
    preds = clf.predict(X_test)
    probs = clf.predict_proba(X_test)[:,1]
    print(classification_report(y_test, preds))
    print("ROC AUC:", roc_auc_score(y_test, probs))
    os.makedirs("../api", exist_ok=True)
    joblib.dump(clf, "../api/model.joblib")
    print("Saved model to ../api/model.joblib")

if __name__ == "__main__":
    main()
