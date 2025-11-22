const video = document.getElementById("video");
const emotionText = document.getElementById("emotion-text");

// Start Webcam
navigator.mediaDevices.getUserMedia({ video: true })
    .then(stream => { video.srcObject = stream })
    .catch(err => console.log("Camera error:", err));

function captureFrame() {
    const canvas = document.createElement("canvas");
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    const ctx = canvas.getContext("2d");
    ctx.drawImage(video, 0, 0);

    const base64Data = canvas.toDataURL("image/jpeg").split(",")[1];

    fetch("/detect_emotion", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ image: base64Data })
    })
    .then(res => res.json())
    .then(data => {
        emotionText.textContent = "Emotion: " + data.emotion;
    })
    .catch(err => console.log(err));
}
