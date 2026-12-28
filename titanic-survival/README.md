# Titanic Survival Prediction

A practice ML project: explore the Titanic data with Seaborn, then predict who survived.

## Findings
1. 74% of women survived against 19% of men, and first class did better than third.
2. About 70% of children aged 5 or under survived, against 38% of all passengers.
3. Random Forest scored 82.7% on the test set and Logistic Regression 78.8%. That is a difference of only 7 of 179 passengers.

Cross-validation on the training data: Random Forest 81.6%, Logistic Regression 78.9%.

![Survival by class and sex](survival_by_class_sex.png)
![Survival by age](survival_by_age.png)

## Run
```
pip install -r requirements.txt
python titanic.py
```
The dataset is downloaded by Seaborn, so the first run needs internet.
