// script.js

// ---- Text-to-Speech Function ----
function speakText(text) {
    let speech = new SpeechSynthesisUtterance(text);
    speech.lang = "en-US";
    speech.pitch = 1;
    speech.rate = 1;
    speech.volume = 1;
    window.speechSynthesis.speak(speech);
}

// ---- Resume Analyzer ----
async function analyzeResume() {
    let resumeText = document.getElementById("resumeText").value;
    if (!resumeText) {
        alert("Please paste your resume text first.");
        return;
    }

    let response = await fetch("/analyze_resume", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ resume: resumeText })
    });

    let result = await response.json();
    let output = "Skills Found: " + result.skills.join(", ");
    document.getElementById("resumeResult").innerText = output;
    speakText(output); // Speak result
}

// ---- Chat / Interview ----
async function sendMessage() {
    let input = document.getElementById("userInput");
    let message = input.value;
    if (!message) return;

    addMessage("user", message);

    let response = await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: message })
    });

    let result = await response.json();

    addMessage("ai", result.reply);
    speakText(result.reply); // Speak AI reply

    input.value = "";
}

// ---- Helper: Add message bubble ----
function addMessage(sender, text) {
    let chat = document.getElementById("chatWindow");
    let bubble = document.createElement("div");
    bubble.className = sender === "user" ? "user-bubble" : "ai-bubble";
    bubble.innerText = text;
    chat.appendChild(bubble);
    chat.scrollTop = chat.scrollHeight;
}

// ---- Optional: List available voices in console ----
function listVoices() {
    let voices = window.speechSynthesis.getVoices();
    console.log("Available Voices:", voices);
}
window.speechSynthesis.onvoiceschanged = listVoices;    