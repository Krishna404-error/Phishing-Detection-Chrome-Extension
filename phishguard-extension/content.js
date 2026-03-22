if (document.querySelector('input[type="password"]')) {

    const url = window.location.href;

    fetch("http://localhost:5000/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            features: [1,0,1,0,1,0,1,0,1,0]
        })
    })
    .then(response => response.json())
    .then(data => {
        alert("Prediction: " + data.prediction);
    })
    .catch(function(error) {
        alert("Error connecting to ML model");
    });

}