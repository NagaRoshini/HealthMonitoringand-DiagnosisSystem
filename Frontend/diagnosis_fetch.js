document.getElementById("diagnosisForm").addEventListener("submit", async (e)=>{
    e.preventDefault();

    let payload = {
        name: document.getElementById("name").value,
        age: parseInt(document.getElementById("age").value),
        bp: parseInt(document.getElementById("bp").value),
        sugar: parseInt(document.getElementById("sugar").value),
        cholesterol: parseInt(document.getElementById("cholesterol").value),
        fever: document.getElementById("fever").checked ? 1 : 0,
        cough: document.getElementById("cough").checked ? 1 : 0,
        fatigue: document.getElementById("fatigue").checked ? 1 : 0,
        nausea: document.getElementById("nausea").checked ? 1 : 0,
        headache: document.getElementById("headache").checked ? 1 : 0,
        breath: document.getElementById("breath").checked ? 1 : 0
    };

    // Call ML backend
    let res = await fetch("http://127.0.0.1:5000/predict", {
        method:"POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify(payload)
    });

    let data = await res.json();
    document.getElementById("result").innerText = 
        `Disease: ${data.disease}\nSuggestion: ${data.suggestion}`;
});
