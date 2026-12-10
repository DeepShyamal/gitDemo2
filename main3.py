import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score


data = pd.read_csv("train.csv")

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

categorical_features = ["Neighborhood"]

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

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", LinearRegression())
])

model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("MAE:", round(mae, 2))
print("R2 Score:", round(r2, 4))

print("\nActual vs Predicted:")

for actual, predicted in zip(y_test.head(10), predictions[:10]):
    print("Actual:", actual, "Predicted:", round(predicted, 2))

print("\nAvailable Neighborhoods:")
print(sorted(data["Neighborhood"].dropna().unique()))

print("\nEnter house details:")

quality = int(input("Overall Quality (1-10): "))
condition = int(input("Overall Condition (1-10): "))
area = float(input("Living Area: "))
basement = float(input("Basement Area: "))
first_floor = float(input("1st Floor Area: "))
second_floor = float(input("2nd Floor Area: "))
full_bath = int(input("Full Bathrooms: "))
half_bath = int(input("Half Bathrooms: "))
bedrooms = int(input("Bedrooms: "))
kitchens = int(input("Kitchens: "))
rooms = int(input("Total Rooms: "))
fireplaces = int(input("Fireplaces: "))
garage_cars = int(input("Garage Cars: "))
garage_area = float(input("Garage Area: "))
wood_deck = float(input("Wood Deck Area: "))
open_porch = float(input("Open Porch Area: "))
year_built = int(input("Year Built: "))
year_remod = int(input("Year Remodeled: "))
neighborhood = input("Neighborhood: ")

new_house = pd.DataFrame([{
    "OverallQual": quality,
    "OverallCond": condition,
    "GrLivArea": area,
    "TotalBsmtSF": basement,
    "1stFlrSF": first_floor,
    "2ndFlrSF": second_floor,
    "FullBath": full_bath,
    "HalfBath": half_bath,
    "BedroomAbvGr": bedrooms,
    "KitchenAbvGr": kitchens,
    "TotRmsAbvGrd": rooms,
    "Fireplaces": fireplaces,
    "GarageCars": garage_cars,
    "GarageArea": garage_area,
    "WoodDeckSF": wood_deck,
    "OpenPorchSF": open_porch,
    "YearBuilt": year_built,
    "YearRemodAdd": year_remod,
    "Neighborhood": neighborhood
}])

predicted_price = model.predict(new_house)

print("\nPredicted House Price:", round(predicted_price[0], 2))