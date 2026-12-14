
const form = document.getElementById("predictionForm");
const predictBtn = document.getElementById("predictBtn");
const sampleBtn = document.getElementById("sampleBtn");

// Load sample sensor values
sampleBtn.addEventListener("click", function () {

    form.elements["rpm"].value = 800;
    form.elements["oil_pressure"].value = 3.5;
    form.elements["fuel_pressure"].value = 6;
    form.elements["coolant_pressure"].value = 2.5;
    form.elements["oil_temp"].value = 78;
    form.elements["coolant_temp"].value = 80;

});

// Display loading message
form.addEventListener("submit", function () {

    predictBtn.innerText = "Analysing Engine...";
    predictBtn.disabled = true;

});

// Automatically scroll to prediction result
const result = document.getElementById("result");

if (result) {

    result.scrollIntoView({
        behavior: "smooth"
    });

}

// Remove old result when resetting
form.addEventListener("reset", function () {

    if (result) {
        result.style.display = "none";
    }

});
