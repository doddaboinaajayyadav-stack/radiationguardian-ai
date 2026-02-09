let chart = null;

function analyze() {
  const data = {
    usage_hours: Number(document.getElementById("usage").value),
    connected_devices: Number(document.getElementById("devices").value),
    connection_type: document.getElementById("connection").value,
    night_usage: document.getElementById("night").checked
  };

  fetch("http://127.0.0.1:8000/analyze", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(data)
  })
  .then(res => res.json())
  .then(result => {
    document.getElementById("result").innerHTML = `
      <h3>Exposure Index: ${result.exposure_index}</h3>
      <p><b>Risk Level:</b> ${result.risk_level}</p>
      <p><b>Risks:</b> ${result.identified_risks.join(", ")}</p>
      <p><b>AI Recommendation:</b> ${result.ai_recommendation}</p>
      <p><b>Suggested Actions:</b> ${result.recommended_actions.join(", ")}</p>
    `;
    loadChart();
  });
}

function loadChart() {
  fetch("http://127.0.0.1:8000/history")
    .then(res => res.json())
    .then(data => {
      const labels = data.map(d => d.date);
      const values = data.map(d => d.exposure);

      if (chart) chart.destroy();

      chart = new Chart(document.getElementById("exposureChart"), {
        type: "line",
        data: {
          labels: labels,
          datasets: [{
            label: "Exposure Index",
            data: values,
            borderColor: "blue",
            fill: false,
            tension: 0.2
          }]
        }
      });
    });
}
