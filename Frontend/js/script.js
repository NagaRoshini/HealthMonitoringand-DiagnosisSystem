// ----------------------------------------
// Diagnosis Form Logic
// ----------------------------------------
document.addEventListener("DOMContentLoaded", () => {
  const diagnosisForm = document.getElementById("diagnosisForm");

  if (diagnosisForm) {
    diagnosisForm.addEventListener("submit", function (e) {
      e.preventDefault();

      // Collect form data
      const formData = new FormData(diagnosisForm);
      const userData = {
        age: parseInt(formData.get("age")),
        bp: parseInt(formData.get("bp")),
        sugar: parseInt(formData.get("sugar")),
        cholesterol: parseInt(formData.get("cholesterol")),
        fever: parseInt(formData.get("fever")) || 0,
        cough: parseInt(formData.get("cough")) || 0,
        fatigue: parseInt(formData.get("fatigue")) || 0,
        nausea: parseInt(formData.get("nausea")) || 0,
        headache: parseInt(formData.get("headache")) || 0,
        breath: parseInt(formData.get("breath")) || 0,
        district: formData.get("district") || "Others"
      };

      // Show loading message
      const resultDiv = document.getElementById("result");
      resultDiv.innerHTML = `<p>⏳ Checking health condition...</p>`;

      // Connect with Flask backend
      fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(userData)
      })
        .then(response => {
          if (!response.ok) {
            throw new Error("Backend error");
          }
          return response.json(); // Flask will return JSON instead of HTML
        })
        .then(data => {
          // Remove undefined disease line
          const condition = data.condition || "Mild";
          const suggestion = data.suggestion || "💧 Take rest, stay hydrated, and monitor symptoms.";
          const hospitals = data.hospitals || [];

          // Display results
          let hospitalsHTML = "";
          if (hospitals.length > 0) {
            hospitalsHTML = `
              <h4>🏥 Nearby Hospitals in ${userData.district}:</h4>
              <ul>
                ${hospitals.map(h => `<li>${h.name} - OP Fee: ₹${h.fee}</li>`).join("")}
              </ul>`;
          } else {
            hospitalsHTML = `<p>No hospitals found for this district.</p>`;
          }

          resultDiv.innerHTML = `
            <h3>Condition: ${condition}</h3>
            <p>Suggestion: ${suggestion}</p>
            ${hospitalsHTML}
          `;
        })
        .catch(error => {
          console.error("Error:", error);
          resultDiv.innerHTML = `<p style="color:red;">⚠️ Error connecting to backend. Please check if Flask is running.</p>`;
        });
    });
  }
});



  // ----------------------------------------
  // OP Registration Form Logic
  // ----------------------------------------
  const opForm = document.getElementById("opForm");
  if (opForm) {
    opForm.addEventListener("submit", function (e) {
      e.preventDefault();
      alert("✅ OP Registration submitted successfully!");
      window.location.href = "payment.html"; // Redirect to payment page
    });
  

  }

  // ----------------------------------------
  // Payment Receipt PDF Logic
  // ----------------------------------------
  const downloadBtn = document.getElementById("downloadBtn");
  if (downloadBtn) {
    const patientName = document.getElementById("patientName").innerText || "John Doe";
    const paymentId = document.getElementById("paymentId").innerText || "RZP1234567890";
    const amount = document.getElementById("amount").innerText || "500";

    downloadBtn.addEventListener("click", () => {
      const { jsPDF } = window.jspdf;
      const doc = new jsPDF();

      doc.setFontSize(16);
      doc.text("Health Diagnosis System", 20, 20);
      doc.setFontSize(12);
      doc.text("Payment Receipt", 20, 30);

      doc.text("Patient Name: " + patientName, 20, 50);
      doc.text("Payment ID: " + paymentId, 20, 60);
      doc.text("Amount Paid: ₹" + amount, 20, 70);
      doc.text("Date: " + new Date().toLocaleString(), 20, 80);
      doc.text("Thank you for your payment!", 20, 100);

      doc.save("Payment_Receipt.pdf");
    });

    // Set current date
    const dateSpan = document.getElementById("date");
    if (dateSpan) dateSpan.innerText = new Date().toLocaleString();
  }

  // ----------------------------------------
  // Google Maps - Nearby Hospitals
  // ----------------------------------------
  if (document.getElementById("map")) {
    window.initMap = function () {
      const defaultLocation = { lat: 17.385044, lng: 78.486671 }; // Hyderabad

      const map = new google.maps.Map(document.getElementById("map"), {
        center: defaultLocation,
        zoom: 13,
      });

      const service = new google.maps.places.PlacesService(map);

      service.nearbySearch(
        {
          location: defaultLocation,
          radius: 5000,
          type: ["hospital"],
        },
        (results, status) => {
          if (status === google.maps.places.PlacesServiceStatus.OK) {
            results.forEach(place => createMarker(place, map));
          }
        }
      );

      function createMarker(place, map) {
        if (!place.geometry || !place.geometry.location) return;

        const marker = new google.maps.Marker({
          map,
          position: place.geometry.location,
          title: place.name,
        });

        const infowindow = new google.maps.InfoWindow({
          content: `<strong>${place.name}</strong><br>${place.vicinity}`,
        });

        marker.addListener("click", () => {
          infowindow.open(map, marker);
        });
      }
    };
    // Load map after window load
    window.onload = () => {
      if (typeof google !== "undefined" && google.maps) initMap();
    };
  }

