import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline

df = sns.load_dataset("titanic")

# Explore
print(df.isna().sum())
print(df.groupby(["pclass", "sex"])["survived"].mean())
print("Age 5 or under:", df[df["age"] <= 5]["survived"].mean())

# Charts
sns.barplot(data=df, x="pclass", y="survived", hue="sex")
plt.savefig("survival_by_class_sex.png")
plt.close()

sns.histplot(data=df, x="age", hue="survived", multiple="stack")
plt.savefig("survival_by_age.png")
plt.close()

# Prepare
X = df[["pclass", "sex", "age", "fare"]].copy()
X["sex"] = X["sex"].map({"male": 0, "female": 1})
y = df["survived"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Compare models on training data only; missing ages are filled inside the pipeline
models = {
    "Logistic": LogisticRegression(max_iter=1000),
    "Forest": RandomForestClassifier(max_depth=5, random_state=42),
}
for name, model in models.items():
    pipe = make_pipeline(SimpleImputer(strategy="median"), model)
    print(name, "CV:", cross_val_score(pipe, X_train, y_train, cv=5).mean())
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)
    print(name, "test:", accuracy_score(y_test, pred))
    print(confusion_matrix(y_test, pred))
