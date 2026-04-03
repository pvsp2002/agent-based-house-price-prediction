import pickle
import pandas as pd
import __main__

from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.preprocessing import MultiLabelBinarizer


class AmenitiesTransformer(BaseEstimator, TransformerMixin):

    def __init__(self):
        self.mlb = MultiLabelBinarizer()

    def fit(self, X, y=None):
        X = pd.Series(X.squeeze()).fillna("").apply(lambda x: x.split(", "))
        self.mlb.fit(X)
        return self

    def transform(self, X):
        X = pd.Series(X.squeeze()).fillna("").apply(lambda x: x.split(", "))
        return self.mlb.transform(X)


__main__.AmenitiesTransformer = AmenitiesTransformer


with open("best_model.pkl", "rb") as f:
    model = pickle.load(f)


# ✅ FUNCTION MUST BE OUTSIDE
def predict_house_price(features: dict):

    df = pd.DataFrame([features])
    predicted_now = round(float(model.predict(df)[0]), 2)

    growth_rate = 0.05
    result = f"🏠 Current Predicted Price: {predicted_now} Lakhs\n\n"
    result += "📈 Future 5-Year Forecast:\n"

    for i in range(1, 6):
        future_price = round(predicted_now * ((1 + growth_rate) ** i), 2)
        result += f"Year {i}: {future_price} Lakhs\n"

    return result

