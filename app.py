import pandas as pd

from flask import Flask, render_template, request, jsonify

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score


app = Flask(__name__)


# =========================
# LOAD DATA
# =========================

data = pd.read_csv("train.csv")


# =========================
# FEATURES
# =========================

features = [
    "OverallQual",
    "OverallCond",
    "GrLivArea",
    "TotalBsmtSF",
    "1stFlrSF",
    "2ndFlrSF",
    "FullBath",
    "HalfBath",
    "BedroomAbvGr",
    "KitchenAbvGr",
    "TotRmsAbvGrd",
    "Fireplaces",
    "GarageCars",
    "GarageArea",
    "WoodDeckSF",
    "OpenPorchSF",
    "YearBuilt",
    "YearRemodAdd",
    "Neighborhood"
]


X = data[features]
y = data["SalePrice"]


# =========================
# NUMERIC FEATURES
# =========================

numeric_features = [
    "OverallQual",
    "OverallCond",
    "GrLivArea",
    "TotalBsmtSF",
    "1stFlrSF",
    "2ndFlrSF",
    "FullBath",
    "HalfBath",
    "BedroomAbvGr",
    "KitchenAbvGr",
    "TotRmsAbvGrd",
    "Fireplaces",
    "GarageCars",
    "GarageArea",
    "WoodDeckSF",
    "OpenPorchSF",
    "YearBuilt",
    "YearRemodAdd"
]


# =========================
# CATEGORICAL FEATURES
# =========================

categorical_features = [
    "Neighborhood"
]


# =========================
# PREPROCESSING
# =========================

numeric_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])


categorical_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])


preprocessor = ColumnTransformer([
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])


# =========================
# TRAIN TEST SPLIT
# =========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# =========================
# MODEL
# =========================

model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", LinearRegression())
])


# =========================
# TRAIN MODEL
# =========================

model.fit(X_train, y_train)


# =========================
# MODEL TEST
# =========================

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)


print()
print("==============================")
print("HOUSE PRICE MODEL")
print("==============================")
print("Model trained successfully")
print("MAE:", round(mae, 2))
print("R2 Score:", round(r2, 4))
print("==============================")
print()


# ==================================================
# ROUTE 1 - HOME PAGE
# ==================================================

@app.route("/")
def home():
    return render_template("index.html")


# ==================================================
# ROUTE 2 - GET NEIGHBORHOODS
# ==================================================

@app.route("/neighborhoods")
def neighborhoods():

    neighborhoods = sorted(
        data["Neighborhood"]
        .dropna()
        .unique()
        .tolist()
    )

    return jsonify(neighborhoods)


# ==================================================
# ROUTE 3 - PREDICT HOUSE PRICE
# ==================================================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        house = request.get_json()


        new_house = pd.DataFrame([{

            "OverallQual": house["OverallQual"],

            "OverallCond": house["OverallCond"],

            "GrLivArea": house["GrLivArea"],

            "TotalBsmtSF": house["TotalBsmtSF"],

            "1stFlrSF": house["1stFlrSF"],

            "2ndFlrSF": house["2ndFlrSF"],

            "FullBath": house["FullBath"],

            "HalfBath": house["HalfBath"],

            "BedroomAbvGr": house["BedroomAbvGr"],

            "KitchenAbvGr": house["KitchenAbvGr"],

            "TotRmsAbvGrd": house["TotRmsAbvGrd"],

            "Fireplaces": house["Fireplaces"],

            "GarageCars": house["GarageCars"],

            "GarageArea": house["GarageArea"],

            "WoodDeckSF": house["WoodDeckSF"],

            "OpenPorchSF": house["OpenPorchSF"],

            "YearBuilt": house["YearBuilt"],

            "YearRemodAdd": house["YearRemodAdd"],

            "Neighborhood": house["Neighborhood"]

        }])


        predicted_price = model.predict(new_house)[0]


        return jsonify({

            "success": True,

            "price": round(
                float(predicted_price),
                2
            )

        })


    except Exception as e:

        return jsonify({

            "success": False,

            "error": str(e)

        }), 400


# ==================================================
# START FLASK
# ==================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )