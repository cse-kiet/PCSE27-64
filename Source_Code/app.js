const sourceTabs = document.querySelectorAll(".source-tab");
const fileInput = document.getElementById("fileInput");
const chooseBtn = document.getElementById("chooseBtn");
const dropZone = document.getElementById("dropZone");
const selectedFile = document.getElementById("selectedFile");
const importBtn = document.getElementById("importBtn");
const importResult = document.getElementById("importResult");

let selectedSource = "whatsapp";
let selectedUpload = null;

const guides = {
    whatsapp: {
        title: "WhatsApp chat export",
        subtitle: "or browse a .txt file from your device",
        accept: ".txt",
        steps: [
            "Open the chat you want to remember.",
            "Choose More → Export chat.",
            "Select “Without media” for a smaller file."
        ]
    },
    instagram: {
        title: "Instagram information export",
        subtitle: "or browse a downloaded .json file",
        accept: ".json",
        steps: [
            "Open Accounts Center → Your information and permissions.",
            "Download your information in JSON format.",
            "Choose an activity or message JSON file."
        ]
    },
    youtube: {
        title: "YouTube Google Takeout history",
        subtitle: "or browse a .json or .csv file",
        accept: ".json,.csv",
        steps: [
            "Visit Google Takeout and select YouTube.",
            "Create an export.",
            "Choose Watch history JSON or CSV from the download."
        ]
    },
    generic: {
        title: "Drop your activity data",
        subtitle: "or browse a .json or .csv file",
        accept: ".json,.csv",
        steps: [
            "Prepare a JSON or CSV activity file.",
            "Make sure it contains a date/timestamp and activity/content.",
            "Choose the file and import it into your memory."
        ]
    }
};

function setSource(source) {
    selectedSource = source;

    sourceTabs.forEach(tab => {
        tab.classList.toggle("active", tab.dataset.source === source);
    });

    const guide = guides[source];

    document.getElementById("dropTitle").textContent = guide.title;
    document.getElementById("dropSubtitle").textContent = guide.subtitle;
    document.getElementById("guideTitle").textContent = guide.title;

    const guideSteps = document.getElementById("guideSteps");
    guideSteps.innerHTML = guide.steps.map(step => `<li>${escapeHtml(step)}</li>`).join("");

    fileInput.value = "";
    fileInput.accept = guide.accept;
    selectedUpload = null;
    selectedFile.classList.add("hidden");
    importBtn.classList.add("hidden");
    importResult.classList.add("hidden");
}

sourceTabs.forEach(tab => {
    tab.addEventListener("click", () => setSource(tab.dataset.source));
});

chooseBtn.addEventListener("click", () => fileInput.click());

fileInput.addEventListener("change", event => {
    const file = event.target.files[0];
    if (file) setSelectedFile(file);
});

function setSelectedFile(file) {
    selectedUpload = file;

    selectedFile.textContent = `${file.name} · ${(file.size / 1024).toFixed(1)} KB`;
    selectedFile.classList.remove("hidden");
    importBtn.classList.remove("hidden");
    importResult.classList.add("hidden");
}

dropZone.addEventListener("dragover", event => {
    event.preventDefault();
    dropZone.classList.add("dragover");
});

dropZone.addEventListener("dragleave", () => {
    dropZone.classList.remove("dragover");
});

dropZone.addEventListener("drop", event => {
    event.preventDefault();
    dropZone.classList.remove("dragover");

    const file = event.dataTransfer.files[0];
    if (!file) return;

    const allowed = guides[selectedSource].accept
        .split(",")
        .some(ext => file.name.toLowerCase().endsWith(ext));

    if (!allowed) {
        importResult.textContent = `Please choose a supported file: ${guides[selectedSource].accept}`;
        importResult.classList.remove("hidden");
        return;
    }

    setSelectedFile(file);
});

importBtn.addEventListener("click", async () => {
    if (!selectedUpload) return;

    const formData = new FormData();
    formData.append("file", selectedUpload);

    importBtn.disabled = true;
    importBtn.textContent = "Importing…";

    try {
        const response = await fetch("/api/import", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Import failed.");
        }

        importResult.textContent =
            `Imported ${data.inserted} new memories. ` +
            `Skipped ${data.duplicates} duplicates` +
            (data.invalid ? ` and ${data.invalid} invalid records.` : ".");

        importResult.classList.remove("hidden");

        await loadMemories();

    } catch (error) {
        importResult.textContent = `Import failed: ${error.message}`;
        importResult.classList.remove("hidden");
    } finally {
        importBtn.disabled = false;
        importBtn.textContent = "Import into Memory →";
    }
});

const questionInput = document.getElementById("question");
const askBtn = document.getElementById("askBtn");
const reconstructBtn = document.getElementById("reconstructBtn");
const loading = document.getElementById("loading");
const answerCard = document.getElementById("answerCard");
const answer = document.getElementById("answer");
const sourceBadge = document.getElementById("sourceBadge");
const retrieved = document.getElementById("retrieved");

async function askMemory() {
    const question = questionInput.value.trim();

    if (!question) {
        questionInput.focus();
        return;
    }

    setLoading(true);

    try {
        const response = await fetch(
            `/memory/ask?question=${encodeURIComponent(question)}`
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Request failed.");
        }

        answer.textContent = data.answer || "No answer returned.";
        sourceBadge.textContent = data.source || "Unknown";
        retrieved.textContent =
            data.retrieved_memories !== undefined
                ? `Relevant memories retrieved: ${data.retrieved_memories}`
                : "";

        answerCard.classList.remove("hidden");

    } catch (error) {
        answer.textContent = `Unable to retrieve memory: ${error.message}`;
        sourceBadge.textContent = "Error";
        retrieved.textContent = "";
        answerCard.classList.remove("hidden");
    } finally {
        setLoading(false);
    }
}

async function reconstructAll() {
    setLoading(true);

    try {
        const response = await fetch("/api/reconstruct");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Reconstruction failed.");
        }

        answer.textContent = data.answer || "No reconstruction returned.";
        sourceBadge.textContent = data.source || "Unknown";
        retrieved.textContent =
            data.total_memories !== undefined
                ? `Total memories used: ${data.total_memories}`
                : "";

        answerCard.classList.remove("hidden");

    } catch (error) {
        answer.textContent = `Unable to reconstruct memory: ${error.message}`;
        sourceBadge.textContent = "Error";
        retrieved.textContent = "";
        answerCard.classList.remove("hidden");
    } finally {
        setLoading(false);
    }
}

function setLoading(isLoading) {
    loading.classList.toggle("hidden", !isLoading);
    askBtn.disabled = isLoading;
    reconstructBtn.disabled = isLoading;
}

askBtn.addEventListener("click", askMemory);
reconstructBtn.addEventListener("click", reconstructAll);

questionInput.addEventListener("keydown", event => {
    if (event.key === "Enter") askMemory();
});

document.querySelectorAll(".example").forEach(button => {
    button.addEventListener("click", () => {
        questionInput.value = button.textContent;
        askMemory();
    });
});

document.getElementById("refreshBtn").addEventListener("click", loadMemories);

function escapeHtml(value) {
    return String(value)
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;")
        .replaceAll('"', "&quot;")
        .replaceAll("'", "&#039;");
}

async function checkHealth() {
    try {
        const response = await fetch("/api/health");

        if (!response.ok) throw new Error();

        const status = document.getElementById("status");
        status.classList.add("online");
        status.innerHTML = "<span></span> API Online";

    } catch {
        const status = document.getElementById("status");
        status.innerHTML = "<span></span> API Offline";
    }
}

async function loadMemories() {
    const timeline = document.getElementById("timelineList");

    try {
        const response = await fetch("/api/memories");
        const data = await response.json();

        document.getElementById("totalMemories").textContent = data.count;

        const sources = new Set(data.memories.map(m => m.source));
        const categories = new Set(data.memories.map(m => m.category));

        document.getElementById("totalSources").textContent = sources.size;
        document.getElementById("totalCategories").textContent = categories.size;

        if (!data.memories.length) {
            timeline.innerHTML = `<div class="loading">No memories stored yet.</div>`;
            return;
        }

        timeline.innerHTML = data.memories.map(memory => `
            <article class="memory-card">
                <div class="memory-meta">
                    <span>${escapeHtml(memory.date)}</span>
                    <span>${escapeHtml(memory.time || "")}</span>
                    <span>${escapeHtml(memory.source)}</span>
                    <span>${escapeHtml(memory.category)}</span>
                </div>
                <h3>${escapeHtml(memory.activity)}</h3>
                <p>${escapeHtml(memory.content)}</p>
                <div class="tags">
                    ${(memory.tags || []).map(tag =>
                        `<span class="tag">${escapeHtml(tag)}</span>`
                    ).join("")}
                </div>
            </article>
        `).join("");

    } catch {
        timeline.innerHTML = `
            <div class="loading">
                Could not load memories. Make sure FastAPI is running.
            </div>
        `;
    }
}

setSource("whatsapp");
checkHealth();
loadMemories();
