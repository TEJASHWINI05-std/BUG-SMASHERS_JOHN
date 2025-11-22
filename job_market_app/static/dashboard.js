// Trending Job Chart
new Chart(document.getElementById("jobTrendChart"), {
    type: "bar",
    data: {
        labels: ["AI Engineer", "Software Dev", "Data Analyst", "Cloud Engineer"],
        datasets: [{ label: "Demand Index", data: [90, 80, 70, 85] }]
    }
});

// Salary Chart
new Chart(document.getElementById("salaryChart"), {
    type: "line",
    data: {
        labels: ["Python Dev", "Java Dev", "ML Engineer", "Data Scientist"],
        datasets: [{ label: "₹ Salary (LPA)", data: [6, 5, 12, 15] }]
    }
});