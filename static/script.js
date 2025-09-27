// POST symptoms to Flask backend
function analyzeSymptoms() {
  const userInput = document.getElementById("userInput").value.trim();
  const resultBox = document.getElementById("resultBox");
  const firstAidBox = document.getElementById("firstAidBox");

  if (userInput === "") {
    alert("Please enter symptom(s)!");
    return;
  }

  const symptoms = userInput.split(",").map(s => s.trim());

  fetch("/get_first_aid", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ symptoms: symptoms })
  })
  .then(response => response.json())
  .then(data => {
    const recognized = data.recognized;
    const unrecognized = data.unrecognized;

    // Display recognized symptoms
    if (Object.keys(recognized).length > 0) {
      resultBox.textContent = `Diagnosis: ${Object.keys(recognized).join(", ")}`;
      let html = "";
      for (const symptom in recognized) {
        html += `<h4>${symptom}</h4><ul>`;
        html += recognized[symptom].map(point => `<li>${point}</li>`).join("");
        html += `</ul>`;
      }
      firstAidBox.innerHTML = html;
    }

    // Display unrecognized symptoms
    if (unrecognized.length > 0) {
      firstAidBox.innerHTML += `<p>
        We could not provide instructions for: ${unrecognized.join(", ")}.<br>
        Please consult a doctor for accurate diagnosis and treatment. <br>
        If symptoms worsen or are severe, seek medical attention immediately.
      </p>`;
    }
  })
  .catch(err => console.error("Error:", err));
}

// Prompt function for "Try Now"
function showPrompt() {
  const symptom = prompt("Enter your symptom(s) separated by comma (e.g., fever, cough):");
  if (symptom) {
    document.getElementById("userInput").value = symptom;
    analyzeSymptoms();
  }
}
