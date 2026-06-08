// Frontend Logic

async function askQuestion() {

    const question =
        document.getElementById(
            "question"
        ).value.trim();

    if (!question) {
        alert("Please enter a question");
        return;
    }

    const chatContainer =
        document.getElementById(
            "chat-container"
        );

    // User Message

    chatContainer.innerHTML += `

        <div class="user-message">

            <strong>You:</strong>

            <p>${question}</p>

        </div>

    `;

    // Loading

    chatContainer.innerHTML += `

        <div id="loading">

            Thinking...

        </div>

    `;

    chatContainer.scrollTop =
        chatContainer.scrollHeight;

    try {

        const response =
            await fetch(
                "/chat",
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({
                        question: question
                    })
                }
            );

        const data =
            await response.json();

        // Remove Loading

        const loading =
            document.getElementById(
                "loading"
            );

        if (loading) {
            loading.remove();
        }

        let citationsHtml = "";

        if (
            data.citations &&
            data.citations.length > 0
        ) {

            data.citations.forEach(
                citation => {

                    citationsHtml += `

                        <button
                            class="citation-btn"
                            onclick='showCitation(${JSON.stringify(citation)})'
                        >

                            📄 ${citation.source}

                        </button>

                    `;
                }
            );
        }

        // Answer

        chatContainer.innerHTML += `

            <div class="bot-message">

                <h3>
                    Answer
                </h3>

                <p>
                    ${data.answer}
                </p>

                <div class="citation-section">

                    <h4>
                        Citations
                    </h4>

                    ${citationsHtml}

                </div>

            </div>

        `;

        document.getElementById(
            "question"
        ).value = "";

        chatContainer.scrollTop =
            chatContainer.scrollHeight;

    }
    catch (error) {

        console.error(error);

        const loading =
            document.getElementById(
                "loading"
            );

        if (loading) {
            loading.remove();
        }

        chatContainer.innerHTML += `

            <div class="bot-message">

                <p>
                    Error calling API
                </p>

            </div>

        `;
    }
}


// Citation Modal

function showCitation(citation) {

    document.getElementById(
        "modal-source"
    ).innerText =
        citation.source || "Unknown";

    document.getElementById(
        "modal-page"
    ).innerText =
        citation.page || "N/A";

    document.getElementById(
        "modal-snippet"
    ).innerText =
        citation.snippet || "";

    document.getElementById(
        "open-document"
    ).href =
        citation.url || "#";

    document.getElementById(
        "citation-modal"
    ).style.display =
        "flex";
}


// Close Modal

function closeCitation() {

    document.getElementById(
        "citation-modal"
    ).style.display =
        "none";
}


// Enter Key Support

document.addEventListener(
    "DOMContentLoaded",
    function () {

        const questionInput =
            document.getElementById(
                "question"
            );

        if (questionInput) {

            questionInput.addEventListener(
                "keypress",
                function (event) {

                    if (
                        event.key === "Enter"
                    ) {

                        askQuestion();
                    }

                }
            );

        }

    }
);