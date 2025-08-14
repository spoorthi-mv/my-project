document.getElementById("askBtn").addEventListener("click", async () => {
    const pdfInput = document.getElementById("pdfInput").files[0];
    const question = document.getElementById("questionInput").value;

    if (!pdfInput) {
        alert("Please select a PDF file.");
        return;
    }
    if (!question) {
        alert("Please type a question.");
        return;
    }

    const formData = new FormData();
    formData.append("pdf", pdfInput);
    formData.append("question", question);

    // Show loading message
    const answerDiv = document.getElementById("answerDiv");
    answerDiv.innerText = "Processing... Please wait.";

    try {
        const response = await fetch("/api/ask", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (data.answer) {
            answerDiv.innerText = data.answer;
        } else if (data.error) {
            answerDiv.innerText = "Error: " + data.error;
        } else {
            answerDiv.innerText = "No answer returned.";
        }
    } catch (err) {
        answerDiv.innerText = "Error: " + err.message;
    }
});
