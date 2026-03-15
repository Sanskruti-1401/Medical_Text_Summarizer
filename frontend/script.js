async function generateSummary() {
  const textArea = document.getElementById("inputText");
  const fileInput = document.getElementById("fileInput");
  const loader = document.getElementById("loaderScreen");

  let text = textArea.value.trim();

  loader.style.display = "flex";

  try {
    let response;

    // If user uploads a PDF
    if (fileInput.files.length > 0) {
      const formData = new FormData();
      formData.append("file", fileInput.files[0]);

      response = await fetch("http://127.0.0.1:8000/upload_pdf", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      // Show extracted text in textarea
      textArea.value = data.extracted_text;

      document.getElementById("extractive").innerText = data.extractive_summary;

      document.getElementById("abstractive").innerText =
        data.abstractive_summary;
    }

    // If user pasted text
    else {
      if (!text) {
        alert("Paste research text or upload PDF.");
        loader.style.display = "none";
        return;
      }

      response = await fetch("http://127.0.0.1:8000/summarize", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ text: text }),
      });

      const data = await response.json();

      document.getElementById("extractive").innerText = data.extractive_summary;

      document.getElementById("abstractive").innerText =
        data.abstractive_summary;
    }
  } catch (error) {
    console.error(error);

    document.getElementById("extractive").innerText =
      "Error generating summary.";

    document.getElementById("abstractive").innerText =
      "Error generating summary.";
  }

  loader.style.display = "none";
}
