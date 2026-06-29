// Get HTML elements
const searchForm = document.getElementById("searchForm");
const plateInput = document.getElementById("plate");

const statusText = document.getElementById("status");
const detectedText = document.getElementById("detected");
const vehicleText = document.getElementById("vehicle");
const trackIdText = document.getElementById("trackid");
const snapshot = document.getElementById("snapshot");

// Search button click
searchForm.addEventListener("submit", function(event) {

    event.preventDefault();

    let plate = plateInput.value.trim().toUpperCase();

    if(plate === ""){
        alert("Please enter a vehicle number plate.");
        return;
    }

    fetch("/search", {

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            plate:plate
        })

    })

    .then(response=>response.json())

    .then(data=>{

        statusText.innerHTML = data.status;
        detectedText.innerHTML = data.detected_plate;
        vehicleText.innerHTML = data.vehicle_type;
        trackIdText.innerHTML = data.track_id;

        if(data.snapshot!=""){

            snapshot.src=data.snapshot;
            snapshot.style.display="block";

        }
        else{

            snapshot.style.display="none";

        }

    })

    .catch(error=>{

        console.log(error);

        alert("Server Error");

    });

});