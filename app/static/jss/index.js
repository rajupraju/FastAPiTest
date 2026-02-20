document.addEventListener("DOMContentLoaded", () => {
const protocol = window.location.protocol === "https:" ? "wss" : "ws";
const socket = new WebSocket(`${protocol}://${window.location.host}/ws`);
let selectedUser = null;
const pendingMessages = {};

document.getElementById("sendBtn")
        .addEventListener("click", sendMessage);

socket.onmessage = function(event) {
    console.log("Message from server:", event.data);
    const data = JSON.parse(event.data);

    if (data.type === "online_users") {
        const userList = document.getElementById("onlineUsers");
        userList.innerHTML = "";  // clear old list

        data.users.forEach(user => {
            const li = document.createElement("li");
            li.textContent = user;
            li.onclick = () => selectUser(li, user);
            userList.appendChild(li);
        });
    
    }
    if (data.type === "message") {
        console.log("Message from server recived is-:",data.from, data.text);
        handleIncomingMessage(data.from, data.text);
        }

}

function selectUser(element, username) {
    selectedUser = username;

    // 🔹 Highlight selected user
    document.querySelectorAll("#onlineUsers li").forEach(li => {
        li.classList.remove("selected");
    });
    element.classList.add("selected");

    // 🔹 Update chat header
    document.getElementById("chatWith").textContent = username;
    document.getElementById("chatStatus").textContent = "Online";

    // 🔹 Clear old chat messages
    document.getElementById("chatMessages").innerHTML = "";

    if (pendingMessages[username]) {
        pendingMessages[username].forEach(msg => {
            appendMessage(msg, "left");
        });
    }


    console.log("Chat switched to:", username);
}

// ---------------- SEND & DELETE ----------------
function sendMessage() {
    //alert("sendMessage called");
    console.log("Selected user at send:", selectedUser);

    if (!selectedUser) return;

    const input = document.getElementById("messageInput");
    const text = input.value.trim();
    console.log("messege sednding:", text);
    if (!text) return;

    socket.send(JSON.stringify({
        type: "message",
        to: selectedUser,
        text: text
    }));

    appendMessage(text, "right");

    // 🔥 DELETE pending messages AFTER REPLY
    //delete pendingMessages[selectedUser];

    //input.value = "";
}

// ---------------- HANDLE MESSAGE ----------------
function handleIncomingMessage(from, text) {
    if (!pendingMessages[from]) {
        pendingMessages[from] = [];
    }

    pendingMessages[from].push(text);

    console.log("Recived messege started for Handling");
    // Show immediately ONLY if selected
    if (from === selectedUser) {
        appendMessage(text, "left");
    }
    }
// ---------------- MESSAGE UI ----------------
function appendMessage(text, side) {
    console.log("Recived messege started for appenindg");
    const box = document.getElementById("chatMessages");

    const div = document.createElement("div");
    div.className = `message ${side}`;
    div.innerHTML = `<p>${text}</p>`;

    box.appendChild(div);
    box.scrollTop = box.scrollHeight;
}




});


