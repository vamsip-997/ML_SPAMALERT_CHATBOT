from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

app = FastAPI(title="Spam Alert Dashboard")

# Training data
texts = [
    "free money",
    "hello friend",
    "win cash",
    "hi bro",
    "claim your prize now",
    "meeting at 5 pm",
    "limited time offer",
    "let us catch up tomorrow",
]
labels = [
    "spam",
    "not spam",
    "spam",
    "not spam",
    "spam",
    "not spam",
    "spam",
    "not spam",
]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)

# Helper to identify common spam words found in the message
SPAM_SIGNALS = {"free", "money", "win", "cash", "prize", "claim", "offer", "reward", "now", "limited", "click"}

DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Spam Alert Dashboard</title>
    <style>
        :root {
            --bg-1: #fff5df;
            --bg-2: #ffe7d1;
            --ink: #1b2430;
            --muted: #5d6775;
            --panel: rgba(255, 252, 246, 0.82);
            --border: rgba(27, 36, 48, 0.09);
            --orange: #d96b27;
            --orange-dark: #a94818;
            --teal: #147d72;
            --teal-soft: rgba(20, 125, 114, 0.12);
            --red: #b42318;
            --red-soft: rgba(180, 35, 24, 0.12);
            --gold: #f4c95d;
            --blue: #2d6cdf;
            --shadow: 0 24px 60px rgba(90, 55, 16, 0.12);
            --stat-bg: rgba(255, 255, 255, 0.6);
            --card-bg: white;
            --bot-bubble: #f0f4f8;
            --user-bubble: #d96b27;
        }

        body.dark {
            --bg-1: #0f172a;
            --bg-2: #1e293b;
            --ink: #f8fafc;
            --muted: #94a3b8;
            --panel: rgba(30, 41, 59, 0.85);
            --border: rgba(255, 255, 255, 0.1);
            --orange: #f97316;
            --orange-dark: #fb923c;
            --shadow: 0 24px 60px rgba(0, 0, 0, 0.4);
            --stat-bg: rgba(15, 23, 42, 0.6);
            --card-bg: #1e293b;
            --bot-bubble: #334155;
            --user-bubble: #f97316;
        }

        * {
            box-sizing: border-box;
            transition: background-color 0.3s ease, color 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
        }

        html, body {
            margin: 0;
            min-height: 100%;
        }

        body {
            font-family: "Trebuchet MS", "Segoe UI", sans-serif;
            color: var(--ink);
            background:
                radial-gradient(circle at top left, rgba(244, 201, 93, 0.35), transparent 28%),
                radial-gradient(circle at bottom right, rgba(45, 108, 223, 0.1), transparent 26%),
                linear-gradient(135deg, var(--bg-1) 0%, var(--bg-2) 48%, var(--bg-1) 100%);
            padding: 20px;
        }

        .shell {
            width: min(1220px, 100%);
            margin: 0 auto;
            display: grid;
            gap: 20px;
            min-height: calc(100vh - 40px);
            position: relative;
        }

        .hero,
        .card {
            background: var(--panel);
            backdrop-filter: blur(12px);
            border: 1px solid var(--border);
            border-radius: 28px;
            box-shadow: var(--shadow);
        }

        .hero {
            padding: 28px;
            display: grid;
            gap: 14px;
            position: relative;
        }

        .eyebrow {
            display: inline-flex;
            width: fit-content;
            padding: 8px 12px;
            border-radius: 9999px;
            background: rgba(217, 107, 39, 0.12);
            color: var(--orange-dark);
            font-size: 12px;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.12em;
        }

        h1 {
            margin: 0;
            font-size: clamp(2rem, 4.5vw, 4rem);
            line-height: 0.94;
            letter-spacing: -0.05em;
        }

        .hero-copy {
            margin: 0;
            color: var(--muted);
            font-size: 1rem;
            max-width: 760px;
            line-height: 1.6;
        }

        .layout {
            display: grid;
            grid-template-columns: 1fr 1.2fr 1fr;
            gap: 20px;
            flex: 1;
        }

        .card {
            padding: 24px;
            display: flex;
            flex-direction: column;
        }

        .card h2 {
            margin: 0 0 8px;
            font-size: 1.1rem;
        }

        .subtle {
            margin: 0 0 16px;
            color: var(--muted);
            font-size: 0.9rem;
            line-height: 1.5;
        }

        textarea {
            width: 100%;
            min-height: 140px;
            resize: vertical;
            border: 1px solid rgba(27, 36, 48, 0.12);
            border-radius: 20px;
            padding: 16px;
            background: var(--card-bg);
            color: var(--ink);
            font: inherit;
            outline: none;
            margin-bottom: 12px;
        }

        textarea:focus {
            border-color: var(--orange);
            box-shadow: 0 0 0 5px rgba(217, 107, 39, 0.1);
        }

        .actions {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            margin-bottom: 16px;
        }

        button {
            border: 0;
            border-radius: 9999px;
            padding: 10px 18px;
            font: inherit;
            font-weight: 800;
            cursor: pointer;
            transition: all 0.2s;
        }

        button:hover {
            transform: translateY(-1px);
        }

        .primary {
            color: white;
            background: linear-gradient(135deg, var(--orange), var(--orange-dark));
            box-shadow: 0 8px 20px rgba(169, 72, 24, 0.2);
        }

        .secondary {
            color: var(--ink);
            background: rgba(27, 36, 48, 0.07);
        }

        .voice-btn {
            background: #2d6cdf;
            color: white;
            box-shadow: 0 8px 20px rgba(45, 108, 223, 0.2);
        }
        
        .voice-btn.recording {
            background: #b42318;
            animation: pulse 1.5s infinite;
        }

        @keyframes pulse {
            0% { opacity: 1; }
            50% { opacity: 0.6; }
            100% { opacity: 1; }
        }

        body.dark .secondary {
            background: rgba(255, 255, 255, 0.1);
        }

        .samples {
            display: grid;
            gap: 8px;
            overflow-y: auto;
            max-height: 300px;
            padding-right: 5px;
        }

        .sample {
            background: var(--card-bg);
            border: 1px solid rgba(27, 36, 48, 0.08);
            border-radius: 14px;
            padding: 10px;
            text-align: left;
            color: var(--ink);
            font-size: 0.85rem;
        }

        .sample strong {
            display: block;
            margin-bottom: 2px;
            color: var(--orange-dark);
        }

        /* Chat Styles */
        .chat-container {
            display: flex;
            flex-direction: column;
            height: 500px;
        }

        .chat-messages {
            flex: 1;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 12px;
            padding-right: 10px;
            margin-bottom: 15px;
        }

        .message {
            max-width: 85%;
            padding: 12px 16px;
            border-radius: 18px;
            font-size: 0.95rem;
            line-height: 1.5;
            position: relative;
        }

        .message.bot {
            align-self: flex-start;
            background: var(--bot-bubble);
            color: var(--ink);
            border-bottom-left-radius: 4px;
        }

        .message.user {
            align-self: flex-end;
            background: var(--user-bubble);
            color: white;
            border-bottom-right-radius: 4px;
        }

        .chat-input-wrap {
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
        }

        .chat-input {
            flex: 1;
            min-width: 150px;
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 9999px;
            padding: 10px 20px;
            color: var(--ink);
            font: inherit;
            outline: none;
        }

        /* Result Panel */
        .badge {
            width: fit-content;
            padding: 8px 12px;
            border-radius: 9999px;
            font-size: 0.75rem;
            font-weight: 800;
            text-transform: uppercase;
            margin-bottom: 10px;
        }

        .badge.idle { background: rgba(45, 108, 223, 0.1); color: var(--blue); }
        .badge.safe { background: var(--teal-soft); color: var(--teal); }
        .badge.spam { background: var(--red-soft); color: var(--red); }

        .verdict {
            margin: 0 0 10px;
            font-size: 2rem;
            font-weight: 900;
        }

        .meter-wrap {
            margin: 15px 0;
        }

        .meter {
            height: 10px;
            border-radius: 9999px;
            background: rgba(27, 36, 48, 0.08);
            overflow: hidden;
            margin-top: 5px;
        }

        .meter-fill {
            height: 100%;
            width: 0%;
            background: linear-gradient(90deg, var(--gold), var(--orange));
            transition: width 0.3s;
        }

        .info-box {
            padding: 12px;
            border-radius: 15px;
            background: var(--stat-bg);
            border: 1px solid rgba(27, 36, 48, 0.06);
            margin-top: 10px;
            font-size: 0.9rem;
        }

        #themeToggle {
            position: absolute;
            top: 28px;
            right: 28px;
            z-index: 10;
        }

        @media (max-width: 1100px) {
            .layout { grid-template-columns: 1fr; }
            .chat-container { height: 400px; }
        }
    </style>
</head>
<body>
    <main class="shell">
        <button id="themeToggle" class="secondary" type="button">🌙 Dark Mode</button>

        <section class="hero">
            <span class="eyebrow">Hybrid Voice Assistant</span>
            <h1>Spam Alert Assistant</h1>
            <p class="hero-copy">
                The smart assistant uses our custom ML model to analyze messages. Now with <strong>Voice Input & Output</strong> support.
            </p>
        </section>

        <section class="layout">
            <!-- Left: Analyze Panel -->
            <section class="card">
                <h2>Analyze</h2>
                <textarea id="message" placeholder="Type or paste a message..."></textarea>
                <div class="actions">
                    <button id="analyzeBtn" class="primary">Analyze</button>
                    <button id="clearBtn" class="secondary">Clear</button>
                </div>
                <h2>Samples</h2>
                <div class="samples">
                    <button class="sample" type="button" data-message="win a free gift card now"><strong>Gift Card</strong>win a free gift card now</button>
                    <button class="sample" type="button" data-message="hey how are you doing today"><strong>Greeting</strong>hey how are you doing today</button>
                    <button class="sample" type="button" data-message="claim your reward before it expires"><strong>Reward</strong>claim your reward before it expires</button>
                </div>
            </section>

            <!-- Center: Chat Panel -->
            <section class="card chat-container">
                <h2>Chat Assistant</h2>
                <div id="chatMessages" class="chat-messages">
                    <div class="message bot">Hello! I'm your Spam Alert Assistant. Paste a message, speak to me, or ask "Is this spam?"</div>
                </div>
                <div class="chat-input-wrap">
                    <input type="text" id="chatInput" class="chat-input" placeholder="Ask me something...">
                    <button id="voiceBtn" class="voice-btn">🎤 Speak</button>
                    <button id="sendBtn" class="primary">Send</button>
                </div>
            </section>

            <!-- Right: Results Panel -->
            <aside class="card">
                <h2>Live Result</h2>
                <div id="badge" class="badge idle">Waiting</div>
                <p id="verdict" class="verdict">Ready</p>
                <div class="meter-wrap">
                    <div style="display:flex; justify-content:space-between; font-size:0.8rem; font-weight:700;">
                        <span>Confidence</span>
                        <span id="confidenceText">0%</span>
                    </div>
                    <div class="meter"><div id="meterFill" class="meter-fill"></div></div>
                </div>
                <div class="info-box"><strong>Words:</strong> <span id="wordCount">0</span></div>
                <div class="info-box"><strong>Characters:</strong> <span id="charCount">0</span></div>
                <div id="adviceBox" class="info-box" style="background:rgba(217,107,39,0.05); border-color:rgba(217,107,39,0.1); display:none;">
                    <strong>Advice:</strong> <span id="adviceText"></span>
                </div>
            </aside>
        </section>
    </main>

    <script>
        const messageInput = document.getElementById("message");
        const analyzeBtn = document.getElementById("analyzeBtn");
        const clearBtn = document.getElementById("clearBtn");
        const chatInput = document.getElementById("chatInput");
        const sendBtn = document.getElementById("sendBtn");
        const voiceBtn = document.getElementById("voiceBtn");
        const chatMessages = document.getElementById("chatMessages");
        const badge = document.getElementById("badge");
        const verdict = document.getElementById("verdict");
        const confidenceText = document.getElementById("confidenceText");
        const meterFill = document.getElementById("meterFill");
        const wordCount = document.getElementById("wordCount");
        const charCount = document.getElementById("charCount");
        const adviceBox = document.getElementById("adviceBox");
        const adviceText = document.getElementById("adviceText");
        const themeToggle = document.getElementById("themeToggle");

        // --- Voice Features ---
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        let recognition = null;
        if (SpeechRecognition) {
            recognition = new SpeechRecognition();
            recognition.continuous = false;
            recognition.lang = 'en-US';
            recognition.interimResults = false;

            recognition.onstart = () => {
                voiceBtn.classList.add("recording");
                voiceBtn.textContent = "🛑 Listening...";
            };

            recognition.onend = () => {
                voiceBtn.classList.remove("recording");
                voiceBtn.textContent = "🎤 Speak";
            };

            recognition.onresult = (event) => {
                const transcript = event.results[0][0].transcript;
                chatInput.value = transcript;
                processRequest(transcript, false, true);
            };

            recognition.onerror = (event) => {
                console.error("Speech recognition error", event.error);
                addMessage("Voice input failed. Try typing instead.", "bot");
            };
        } else {
            voiceBtn.style.display = "none";
            console.warn("Speech Recognition not supported in this browser.");
        }

        function speak(text) {
            if ('speechSynthesis' in window) {
                // Cancel current speech if any
                window.speechSynthesis.cancel();
                const utterance = new SpeechSynthesisUtterance(text);
                // Adjust parameters for a better experience
                utterance.rate = 1.0;
                utterance.pitch = 1.0;
                window.speechSynthesis.speak(utterance);
            }
        }

        voiceBtn.addEventListener("click", () => {
            if (recognition) recognition.start();
        });

        // --- Core Logic ---
        themeToggle.addEventListener("click", () => {
            document.body.classList.toggle("dark");
            const isDark = document.body.classList.contains("dark");
            themeToggle.textContent = isDark ? "☀️ Light Mode" : "🌙 Dark Mode";
            localStorage.setItem("theme", isDark ? "dark" : "light");
        });
        if(localStorage.getItem("theme") === "dark") {
            document.body.classList.add("dark");
            themeToggle.textContent = "☀️ Light Mode";
        }

        function addMessage(text, side) {
            const div = document.createElement("div");
            div.className = `message ${side}`;
            div.textContent = text;
            chatMessages.appendChild(div);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }

        function updateResults(data) {
            const isSpam = data.prediction === "spam";
            badge.className = `badge ${isSpam ? 'spam' : 'safe'}`;
            badge.textContent = isSpam ? "Spam" : "Safe";
            verdict.textContent = isSpam ? "Flagged" : "Clean";
            confidenceText.textContent = data.confidence + "%";
            meterFill.style.width = data.confidence + "%";
            wordCount.textContent = data.message.split(/\\s+/).filter(x => x).length;
            charCount.textContent = data.message.length;
            adviceBox.style.display = "block";
            adviceText.textContent = data.advice;
        }

        async function processRequest(text, isAnalysis = false, useVoice = false) {
            if (!text.trim()) return;

            if (!isAnalysis) addMessage(text, "user");
            
            try {
                const response = await fetch(`/predict?msg=${encodeURIComponent(text)}`);
                const data = await response.json();
                
                let botResponse = "";
                if (isAnalysis) {
                    updateResults(data);
                    botResponse = `Analysis complete. I've classified this as ${data.prediction} with ${data.confidence}% confidence. ${data.advice}`;
                } else {
                    botResponse = `I analyzed that as ${data.prediction.toUpperCase()}. `;
                    if (data.signals.length > 0) {
                        botResponse += `Common signals found: ${data.signals.join(", ")}. `;
                    }
                    botResponse += data.advice;
                    updateResults(data);
                }
                
                addMessage(botResponse, "bot");
                if (useVoice) speak(botResponse);

            } catch (e) {
                addMessage("Sorry, I couldn't reach the API.", "bot");
            }
        }

        analyzeBtn.addEventListener("click", () => processRequest(messageInput.value, true));
        sendBtn.addEventListener("click", () => {
            processRequest(chatInput.value);
            chatInput.value = "";
        });
        chatInput.addEventListener("keypress", (e) => {
            if (e.key === "Enter") {
                processRequest(chatInput.value);
                chatInput.value = "";
            }
        });

        document.querySelectorAll(".sample").forEach(btn => {
            btn.addEventListener("click", () => {
                messageInput.value = btn.dataset.message;
                processRequest(btn.dataset.message, true);
            });
        });

        clearBtn.addEventListener("click", () => {
            messageInput.value = "";
            badge.className = "badge idle";
            badge.textContent = "Waiting";
            verdict.textContent = "Ready";
            meterFill.style.width = "0%";
            confidenceText.textContent = "0%";
            adviceBox.style.display = "none";
        });
    </script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
def home():
    return DASHBOARD_HTML

@app.get("/predict")
def predict(msg: str):
    data = vectorizer.transform([msg])
    prediction = model.predict(data)[0]
    confidence = round(float(model.predict_proba(data).max()) * 100, 2)
    
    # Identify signals
    words = msg.lower().split()
    signals = list(set([w for w in words if w in SPAM_SIGNALS]))
    
    # Generate Advice
    if prediction == "spam":
        advice = "Warning: This message shows high spam probability. Avoid clicking links or replying."
    else:
        advice = "This looks safe to me, but keep an eye out for suspicious links anyway."
        
    return {
        "message": msg,
        "prediction": prediction,
        "confidence": confidence,
        "signals": signals,
        "advice": advice
    }
