import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

'''data = pd.read_csv("Hdset.csv")

X = data[["Area", "Bedrooms", "Bathrooms", "Age"]]

y = data["Price"]'''

'''X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Actual Prices:")
print(y_test.values)

print("\nPredicted Prices:")
print(predictions)

mae = mean_absolute_error(y_test, predictions)

print("\nMean Absolute Error:")
print(mae)

r2 = r2_score(y_test, predictions)

print("\nR2 Score:")
print(r2)


new_house = [[1800, 3, 2, 5]]

new_price = model.predict(new_house)

print("\nNew House:")
print("Area: 1800 sqft")
print("Bedrooms: 3")
print("Bathrooms: 2")
print("Age: 5 years")

print("\nPredicted Price:")
print(new_price[0])
'''

data = pd.read_csv("train.csv")

features = [
    "OverallQual",
    "GrLivArea",
    "BedroomAbvGr",
    "FullBath",
    "YearBuilt",
    "Neighborhood"
]

target = "SalePrice"

X = data[features]
y = data[target]

print("\nSelected Features:")
print(X.head())

print("\nTarget:")
print(y.head())




