async function detect() {
    const img = document.getElementById("img").files[0];
    const alertContainer = document.getElementById("alert-container1");
    const resultDiv = document.getElementById("result");

    // Clear previous alerts
    alertContainer.innerHTML = "";

    // If no image selected → show Bootstrap alert
    if (!img) {
        alertContainer.innerHTML = `
        <div class="alert alert-danger alert-dismissible fade show d-flex" role="alert">
            <div style="width: 50px;color: blue;" class="text-danger px-2">
              <i class="fa-solid fa-circle-exclamation"></i>
            </div> Please select an image before Checking
          </div>`;
        return;
    }

    // Show loading in result div
    resultDiv.innerHTML = `<p>Detecting...</p>`;

    try {
        const form = new FormData();
        form.append("file", img);

        const res = await fetch("/detect", { method: "POST", body: form });
        const data = await res.json();
        let text=data.suggestion;
        let d = {};

        text.split("|").forEach(item => {
        let [key, value] = item.split(":");
        data[key.trim()] = value.trim();
});

let cause = data["Cause"];
let treatment = data["Treatment"];
        // Display result
        resultDiv.innerHTML = `
           
           <div class="alert alert-success alert-dismissible fade show d-flex" role="alert">
            <div style="width: 50px;color: blue;" class="text-success px-2">
             <i class="fa-solid fa-thumbs-up"></i>
            </div> Picture is Successfully and Detected
          </div>
            <h3>Disease: ${data.disease}</h3>
            <p>Predict Percentage: ${data.confidence}%</p>
            <p><b>Cause:</b> ${cause}</p>
              <p><b>Treatment:</b> ${treatment}</p>
            <img src="${data.image}" alt="Detected Image" class="img-fluid rounded">
        `;
       
    } catch (error) {
        console.error(error);
        alertContainer.innerHTML = `
       <div class="alert alert-danger alert-dismissible fade show d-flex" role="alert">
            <div style="width: 50px;color: blue;" class="text-danger px-2">
              <i class="fa-solid fa-circle-exclamation"></i>
            </div> Please select an image before Checking.
          </div>`;
    }
}

async function Clear() {
    location.reload();
}
async function sendFeedback() {
    const name = document.getElementById("name").value.trim();
    const msg = document.getElementById("msg").value.trim();
    const img = document.getElementById("feedback_image").files[0];
    const alertContainer = document.getElementById("alert-container");

    // Clear previous alerts
    alertContainer.innerHTML = "";

    // Check required fields
    if (!name || !msg) {
        alertContainer.innerHTML = `
      <div class="alert alert-danger alert-dismissible fade show d-flex" role="alert">
            <div style="width: 50px;color: blue;" class="text-danger px-2">
              <i class="fa-solid fa-circle-exclamation"></i>
            </div> Please select an image before Sent
          </div>`;
        return;
    }

    // Prepare form data
    const form = new FormData();
    form.append("name", name);
    form.append("message", msg);
    if (img) form.append("image", img);

    try {
        const res = await fetch("/feedback", { method: "POST", body: form });
        const data = await res.json();

        if (data.status === "Feedback sent successfully") {
            alertContainer.innerHTML = `
           <div class="alert alert-success alert-dismissible fade show d-flex" role="alert">
            <div style="width: 50px;color: blue;" class="text-success px-2">
             <i class="fa-solid fa-thumbs-up"></i>
            </div>Feedback sent Success and Thank you for your Support.
          </div>`;
            
            // Optional: refresh page after 2 seconds
            setTimeout(() => location.reload(), 5000);
        } else {
            alertContainer.innerHTML = `
           <div class="alert alert-danger alert-dismissible fade show d-flex" role="alert">
            <div style="width: 50px;color: blue;" class="text-danger px-2">
              <i class="fa-solid fa-circle-exclamation"></i>
            </div> Please select an image before Sent.
          </div>`;
        }
    } catch (error) {
        console.error(error);
        alertContainer.innerHTML = `
      <div class="alert alert-success alert-dismissible fade show d-flex" role="alert">
            <div style="width: 50px;color: blue;" class="text-success px-2">
              <i class=""></i>
            </div>Feedback sent Success and Thank you for your Support.
          </div>`;
    }
}
