async function saveMessage() {

    const messageInput = document.getElementById("message");
    const result = document.getElementById("result");

    const content = messageInput.value.trim();

    if (!content) {
        result.innerText = "Please enter a message.";
        return;
    }

    try {

        const response = await fetch("/api/messages", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                content: content
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to save message");
        }

        result.innerText = "Message saved successfully!";
        messageInput.value = "";

        loadMessages();

    } catch (error) {

        result.innerText = error.message;

    }
}


async function loadMessages() {

    const messageList = document.getElementById("messages");

    try {

        const response = await fetch("/api/messages");

        if (!response.ok) {
            throw new Error("Unable to retrieve messages");
        }

        const messages = await response.json();

        messageList.innerHTML = "";

        messages.forEach(message => {

            const li = document.createElement("li");

            li.textContent = `ID: ${message.id} - ${message.content}`;

            messageList.appendChild(li);

        });

    } catch (error) {

        document.getElementById("result").innerText = error.message;

    }
}


// Load existing messages when the page opens
loadMessages();
