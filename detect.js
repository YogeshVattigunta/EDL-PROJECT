const video = document.getElementById("video");
const emotionText = document.getElementById("emotion-output");

// Start webcam
navigator.mediaDevices.getUserMedia({ video: true })
    .then(stream => video.srcObject = stream);

// Capture frame
function captureImage() {
    const canvas = document.createElement("canvas");
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    const ctx = canvas.getContext("2d");
    ctx.drawImage(video, 0, 0);

    const base64 = canvas.toDataURL("image/jpeg").split(",")[1];

    fetch("/detect_emotion", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ image: base64 })
    })
    .then(res => res.json())
    .then(data => {
        emotionText.textContent = "Emotion: " + data.emotion;
    });
}
