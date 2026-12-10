const neighborhoodSelect =
    document.getElementById("Neighborhood");


async function loadNeighborhoods() {

    try {

        const response = await fetch("/neighborhoods");

        const neighborhoods = await response.json();


        neighborhoods.forEach(function(neighborhood) {

            const option = document.createElement("option");

            option.value = neighborhood;

            option.textContent = neighborhood;

            neighborhoodSelect.appendChild(option);

        });

    }

    catch (error) {

        console.error("Could not load neighborhoods:", error);

    }

}


loadNeighborhoods();



document
    .getElementById("predictButton")
    .addEventListener("click", async function() {


        const house = {

            OverallQual:
                Number(document.getElementById("OverallQual").value),

            OverallCond:
                Number(document.getElementById("OverallCond").value),

            GrLivArea:
                Number(document.getElementById("GrLivArea").value),

            TotalBsmtSF:
                Number(document.getElementById("TotalBsmtSF").value),

            "1stFlrSF":
                Number(document.getElementById("1stFlrSF").value),

            "2ndFlrSF":
                Number(document.getElementById("2ndFlrSF").value),

            FullBath:
                Number(document.getElementById("FullBath").value),

            HalfBath:
                Number(document.getElementById("HalfBath").value),

            BedroomAbvGr:
                Number(document.getElementById("BedroomAbvGr").value),

            KitchenAbvGr:
                Number(document.getElementById("KitchenAbvGr").value),

            TotRmsAbvGrd:
                Number(document.getElementById("TotRmsAbvGrd").value),

            Fireplaces:
                Number(document.getElementById("Fireplaces").value),

            GarageCars:
                Number(document.getElementById("GarageCars").value),

            GarageArea:
                Number(document.getElementById("GarageArea").value),

            WoodDeckSF:
                Number(document.getElementById("WoodDeckSF").value),

            OpenPorchSF:
                Number(document.getElementById("OpenPorchSF").value),

            YearBuilt:
                Number(document.getElementById("YearBuilt").value),

            YearRemodAdd:
                Number(document.getElementById("YearRemodAdd").value),

            Neighborhood:
                document.getElementById("Neighborhood").value

        };


        const requiredFields = [

            house.OverallQual,
            house.OverallCond,
            house.GrLivArea,
            house.TotalBsmtSF,
            house["1stFlrSF"],
            house["2ndFlrSF"],
            house.TotRmsAbvGrd,
            house.GarageArea,
            house.YearBuilt,
            house.YearRemodAdd

        ];


        for (let value of requiredFields) {

            if (!value || value < 0) {

                alert("Please fill all property details.");

                return;

            }

        }


        if (house.Neighborhood === "") {

            alert("Please select a neighborhood.");

            return;

        }


        const button =
            document.getElementById("predictButton");


        button.disabled = true;

        button.textContent = "Predicting...";


        try {

            const response = await fetch("/predict", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(house)

            });


            const result = await response.json();


            if (!result.success) {

                throw new Error(result.error);

            }


            const price =
                result.price.toLocaleString("en-US", {
                    minimumFractionDigits: 2,
                    maximumFractionDigits: 2
                });


            document.getElementById("predictedPrice")
                .textContent = "$" + price;


            document
                .getElementById("resultBox")
                .classList.remove("hidden");


            document
                .getElementById("prediction")
                .scrollIntoView({
                    behavior: "smooth"
                });


        }

        catch (error) {

            console.error(error);

            alert(
                "Prediction failed.\n\n" +
                error.message
            );

        }


        button.disabled = false;

        button.textContent = "Predict House Price";

    });