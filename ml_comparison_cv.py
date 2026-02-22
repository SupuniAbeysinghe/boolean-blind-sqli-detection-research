import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("final_dataset_realistic.csv")

X = df["input_data"].astype(str)
y = df["label"]

vectorizer = TfidfVectorizer(ngram_range=(1,2))
X_vectorized = vectorizer.fit_transform(X)

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "SVM": LinearSVC(),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42)
}

for name, model in models.items():
    scores = cross_val_score(model, X_vectorized, y, cv=5, scoring='f1')
    print(f"\n{name} 5-Fold CV F1 Scores: {scores}")
    print("Average F1:", scores.mean())




