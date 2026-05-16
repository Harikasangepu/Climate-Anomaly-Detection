let chart;

function checkClimate() {
    const city = document.getElementById("city").value;

    fetch("http://127.0.0.1:5000/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ city })
    })
    .then(res => res.json())
    .then(data => {
        window.graphData = data.graph;
        document.getElementById("result").innerHTML =
            `Status: ${data.status}<br>
             ${data.explanation}<br>
             Today: ${data.today_temp}°C | Normal: ${data.historical_avg}°C`;
    });
}

function showGraph() {
    const ctx = document.getElementById("chart");

    if (chart) chart.destroy();

    chart = new Chart(ctx, {
        type: "line",
        data: {
            labels: window.graphData.years,
            datasets: [{
                label: "Monthly Avg Temperature",
                data: window.graphData.temps,
                borderColor: "red",
                fill: false
            }]
        }
    });
}






