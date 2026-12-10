import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Load dataset
data = pd.read_csv("train.csv")


# Features
features = [
    "OverallQual",
    "GrLivArea",
    "BedroomAbvGr",
    "FullBath",
    "YearBuilt",
    "Neighborhood"
]

X = data[features]

# Target
y = data["SalePrice"]


# Numerical columns
numeric_features = [
    "OverallQual",
    "GrLivArea",
    "BedroomAbvGr",
    "FullBath",
    "YearBuilt"
]

# Categorical column
categorical_features = [
    "Neighborhood"
]


# Numerical preprocessing
numeric_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median"))
    ]
)


# Categorical preprocessing
categorical_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]
)


# Combine preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)


# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Create model
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("regressor", LinearRegression())
    ]
)


# Train model
model.fit(X_train, y_train)

print("Model trained successfully!")


# Make predictions
predictions = model.predict(X_test)


# Compare actual and predicted
print("\nActual vs Predicted Prices")

for actual, predicted in zip(y_test.head(10), predictions[:10]):
    print("Actual:", actual, "Predicted:", round(predicted, 2))


# Make predictions
predictions = model.predict(X_test)


# Compare actual and predicted
print("\nActual vs Predicted Prices")

for actual, predicted in zip(y_test.head(10), predictions[:10]):
    print("Actual:", actual, "Predicted:", round(predicted, 2))


# Evaluation

mae = mean_absolute_error(y_test, predictions)

r2 = r2_score(y_test, predictions)


print("\nMean Absolute Error:")
print(mae)

print("\nR2 Score:")
print(r2)

# Interactive prediction

print("\nAvailable Neighborhoods:")
print(sorted(data["Neighborhood"].dropna().unique()))


print("\n--- House Price Prediction ---")

quality = int(input("Enter Overall Quality (1-10): "))
area = float(input("Enter Living Area in sqft: "))
bedrooms = int(input("Enter Number of Bedrooms: "))
bathrooms = int(input("Enter Number of Full Bathrooms: "))
year_built = int(input("Enter Year Built: "))
neighborhood = input("Enter Neighborhood: ")


# Create new house
new_house = pd.DataFrame([{
    "OverallQual": quality,
    "GrLivArea": area,
    "BedroomAbvGr": bedrooms,
    "FullBath": bathrooms,
    "YearBuilt": year_built,
    "Neighborhood": neighborhood
}])


# Predict
predicted_price = model.predict(new_house)


print("\nPredicted House Price:")
print("$", round(predicted_price[0], 2))