import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

# Create output directory if it doesn't exist
output_dir = 'results/2_decision_tree'
os.makedirs(output_dir, exist_ok=True)

# Load dataset
df = pd.read_csv('data/lawsuit_results.csv')

# Inspect data
df.info()
print(df.isnull().sum())

# Encode categorical columns
df_encoded = pd.get_dummies(df, columns=['Case Type'], drop_first=True)

# Split features and target
X = df_encoded.drop('Outcome', axis=1)
y = df_encoded['Outcome']

# Train/test split (80/20)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

dt_model = DecisionTreeClassifier(random_state=42)
dt_model.fit(X_train, y_train)

y_pred = dt_model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")
print(classification_report(y_test, y_pred))

plt.figure(figsize=(20, 10))
plot_tree(dt_model, feature_names=X.columns, class_names=['0'], filled=True, rounded=True, fontsize=10)
plt.savefig(os.path.join(output_dir, 'decision_tree.png'))
# plt.show()
