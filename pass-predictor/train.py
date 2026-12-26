import pandas as pd
import joblib
from sklearn.linear_model import LogisticRegression

# Made-up practice data
data = pd.DataFrame({
    "Hours":      [1,2,2,3,3,4,4,5,5,6, 1,2,3,4,5,6,7,7,8,8],
    "Attendance": [40,55,85,50,90,45,80,55,90,50, 90,60,75,65,75,85,60,90,70,95],
    "Result":     [0,0,0,0,1,0,1,0,1,1, 0,0,0,1,1,1,1,1,1,1],
})

model = LogisticRegression()
model.fit(data[["Hours", "Attendance"]], data["Result"])
joblib.dump(model, "pass_model.pkl")
