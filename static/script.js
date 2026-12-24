async function checkWebsite() {
    const url = document.getElementById("url").value.trim();
    const result = document.getElementById("result");

    if (!url) {
        result.innerHTML = "Please enter a website URL";
        result.style.color = "red";
        return;
    }

    result.innerHTML = "Analyzing website...";
    result.style.color = "blue";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ url: url })
        });

        const data = await response.json();

        if (!response.ok) {
            result.innerHTML = data.error || "Unable to analyze URL";
            result.style.color = "red";
            return;
        }

        result.innerHTML =
            "<h3>" + data.result + "</h3>" +
            "<p>" + data.reason + "</p>" +
            "<p>Phishing Probability: " + data.phishing_probability + "%</p>" +
            "<p>Legitimate Probability: " + data.legitimate_probability + "%</p>";

        if (data.result === "Suspicious" || data.result === "Phishing") {
            result.style.color = "red";
        } else {
            result.style.color = "green";
        }

    } catch (error) {
        result.innerHTML = "Server connection failed";
        result.style.color = "red";
    }
}
