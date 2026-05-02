async function detect() {
    let img = document.getElementById("img").files[0];
    let form = new FormData();
    form.append("file", img);

    let res = await fetch("/detect", { method: "POST", body: form });
    let data = await res.json();

    document.getElementById("result").innerHTML = `
        <h3>Disease: ${data.disease}</h3>
        <p>Confidence: ${data.confidence}%</p>
        <p>${data.suggestion}</p>
        <img src="${data.image}" width="50%">
    `;
}

async function sendFeedback() {
    let form = new FormData();
    form.append("name", document.getElementById("name").value);
    form.append("message", document.getElementById("msg").value);

    let res = await fetch("/feedback", { method: "POST", body: form });
    alert("Feedback sent to admin");
}
