// Load countries dynamically from backend
fetch("http://127.0.0.1:5000/countries")
    .then(res => res.json())
    .then(data => {
        const countrySelect = document.getElementById("country");

        data.forEach(country => {
            let option = document.createElement("option");
            option.value = country;
            option.text = country;
            countrySelect.appendChild(option);
        });
    })
    .catch(err => console.error("Error loading countries:", err));


// Predict function
function predict() {

    const country = document.getElementById("country").value;
    const year = parseInt(document.getElementById("year").value);
    const source = document.getElementById("source").value;

    const resultText = document.getElementById("result");

    // 🔴 Validation
    if (!country || !year || !source) {
        resultText.innerText = "Please fill all fields!";
        return;
    }

    if (year < 1900 || year > 2100) {
        resultText.innerText = "Enter valid year (1900–2100)";
        return;
    }

    resultText.innerText = "Predicting...";

    fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ country, year, source })
    })
        .then(res => res.json())
        .then(data => {

            if (data.error) {
                resultText.innerText = "Error: " + data.error;
                return;
            }

            resultText.innerText =
                "Predicted annual CO2 in million ton is " + data.prediction;

        })
        .catch(err => {
            console.error(err);
            resultText.innerText = "Server error. Check backend.";
        });
}

