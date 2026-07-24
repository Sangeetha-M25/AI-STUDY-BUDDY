async function generateContent() {

    const topic = document.getElementById("topic").value.trim();
    const mode = document.getElementById("mode").value;

    const result = document.getElementById("result");
    const button = document.querySelector("button");

    // Validate input
    if (topic === "") {
        result.innerHTML = "<p style='color:red;'>Please enter a topic.</p>";
        return;
    }

    // Disable button while generating
    button.disabled = true;
    button.innerHTML = "Generating...";

    // Loading message
    result.innerHTML = `
        <div style="text-align:center;">
            <h3>🤖 AI is generating your answer...</h3>
            <p>Please wait...</p>
        </div>
    `;

    try {

        const response = await fetch(
            "http://13.200.229.252:8000/generate",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    topic: topic,
                    mode: mode
                })
            }
        );

        const data = await response.json();

        result.innerHTML = `
            <pre>${data.response || data.error}</pre>
        `;

    } catch (error) {

        result.innerHTML = `
            <p style="color:red;">
                ❌ Error connecting to backend.
            </p>
        `;

    } finally {

        // Enable button again
        button.disabled = false;
        button.innerHTML = "Generate";

    }
}