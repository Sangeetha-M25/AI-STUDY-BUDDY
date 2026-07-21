async function generateContent() {

    const topic = document.getElementById("topic").value;
    const mode = document.getElementById("mode").value;

    const result = document.getElementById("result");

    result.innerHTML = "Generating AI response...";


    try {

        const response = await fetch(
            "http://127.0.0.1:8000/generate",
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

        result.innerHTML = data.response || data.error;


    } catch(error) {

        result.innerHTML = 
        "Error connecting to backend";

    }

}