
/* =====================================
   ETH GPT - JAVASCRIPT
===================================== */

// DOM ELEMENTS
const chatBox = document.getElementById("chatBox");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");

// Add a message to the chat
function addMessage(message, sender) {
    const messageDiv = document.createElement("div");

    messageDiv.classList.add(
        "message",
        sender === "user" ? "user-message" : "ai-message"
    );

    messageDiv.textContent = message;

    chatBox.appendChild(messageDiv);

    chatBox.scrollTop = chatBox.scrollHeight;
}

// Send message
async function sendMessage() {
    const message = userInput.value.trim();

    if (!message) return;

    addMessage(message, "user");

    userInput.value = "";

    const loading = document.createElement("div");
    loading.className = "message ai-message";
    loading.textContent = "ETH GPT is thinking...";

    chatBox.appendChild(loading);
    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        // Connect to your Python backend
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        if (!response.ok) {
            throw new Error("Server connection failed");
        }

        const data = await response.json();

        loading.remove();

        addMessage(
            data.reply || "No response received.",
            "ai"
        );

    } catch (error) {
        loading.remove();

        addMessage(
            "ETH GPT is currently unavailable. Please check your backend server.",
            "ai"
        );

        console.error(error);
    }
}

// SEND BUTTON
if (sendBtn) {
    sendBtn.addEventListener("click", sendMessage);
}

// ENTER KEY
if (userInput) {
    userInput.addEventListener("keydown", function(event) {
        if (event.key === "Enter") {
            sendMessage();
        }
    });
}

// CLEAR CHAT
function clearChat() {
    if (chatBox) {
        chatBox.innerHTML = "";
        addMessage(
            "Hello! Welcome to ETH GPT. How can I help you today?",
            "ai"
        );
    }
}

// MOBILE MENU
function toggleMenu() {
    const menu = document.getElementById("mobileMenu");

    if (menu) {
        menu.classList.toggle("active");
    }
}

// WELCOME MESSAGE
window.addEventListener("DOMContentLoaded", function() {
    if (chatBox && chatBox.children.length === 0) {
        addMessage(
            "Hello! I am ETH GPT. Ask me anything!",
            "ai"
        );
    }
});
