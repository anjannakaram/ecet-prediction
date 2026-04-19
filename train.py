import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import joblib

data = pd.read_csv("dataset.csv")

data['Special'] = data['Special'].fillna("None").str.strip()
data['Gender'] = data['Gender'].str.strip()
data['Category'] = data['Category'].str.strip()
data['Branch'] = data['Branch'].str.strip()

le_branch = LabelEncoder()
le_category = LabelEncoder()
le_gender = LabelEncoder()
le_special = LabelEncoder()

data['Branch_enc'] = le_branch.fit_transform(data['Branch'])
data['Category_enc'] = le_category.fit_transform(data['Category'])
data['Gender_enc'] = le_gender.fit_transform(data['Gender'])
data['Special_enc'] = le_special.fit_transform(data['Special'])

def classify(rank):
    if rank < 800:
        return 2
    elif rank < 1800:
        return 1
    else:
        return 0
data['Label'] = data['Last_Rank'].apply(classify)

X = data[['Last_Rank','Branch_enc','Category_enc','Gender_enc','Special_enc']]
y = data['Label']

model = RandomForestClassifier(n_estimators=120, random_state=42)
model.fit(X, y)

joblib.dump({
    "model": model,
    "le_branch": le_branch,
    "le_category": le_category,
    "le_gender": le_gender,
    "le_special": le_special
}, "model.pkl")
print(" Model trained successfully")