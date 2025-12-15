function analyzeIssue() {
    const issue = document.getElementById("issue").value.trim();
    const result = document.getElementById("result");
    const loader = document.getElementById("loader");
    const button = document.getElementById("analyzeBtn");

    if (!issue) {
        result.classList.remove("hidden");
        result.textContent = "⚠️ Please enter a software issue.";
        return;
    }

    result.classList.add("hidden");
    loader.classList.remove("hidden");
    button.disabled = true;
    button.textContent = "Analyzing...";

    fetch("http://localhost:8080/cases/resolve", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ issue })
    })
    .then(res => res.json())
    .then(data => {
        loader.classList.add("hidden");
        result.classList.remove("hidden");
        result.innerHTML = formatResponse(data.recommendation);
    })
    .catch(() => {
        loader.classList.add("hidden");
        result.classList.remove("hidden");
        result.textContent = "❌ Unable to connect to server. Please try again.";
    })
    .finally(() => {
        button.disabled = false;
        button.textContent = "Analyze Issue";
    });
}
function formatResponse(text) {
    return text
        .replace("Root Cause:", "<h3>Root Cause</h3><p>")
        .replace("Fix Steps:", "</p><h3>Fix Steps</h3><ol>")
        .replace(/(\d+)\.\s/g, "<li>")
        .replace("Best Practices:", "</ol><h3>Best Practices</h3><ul>")
        .replace(/-\s/g, "<li>")
        + "</ul>";
}

