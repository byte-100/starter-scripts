from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

# Features: [study_hours, practice_problems] -> Target: 1 = passed, 0 = needs review
X = [[1, 5], [2, 10], [3, 15], [4, 25], [5, 30], [6, 40], [1.5, 4], [5.5, 35]]
y = [0, 0, 1, 1, 1, 1, 0, 1]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
model = LogisticRegression()
model.fit(X_train, y_train)
preds = model.predict(X_test)

print("Test accuracy:", accuracy_score(y_test, preds))
