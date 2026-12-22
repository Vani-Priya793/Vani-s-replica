const chatForm = document.getElementById("chat-form");
const chatInput = document.getElementById("chat-input");
const messages = document.getElementById("messages");

function addMessage(text, who) {
  const wrap = document.createElement("div");
  wrap.className = `message ${who}`;
  const avatar = document.createElement("div");
  avatar.className = "mini-avatar";
  avatar.textContent = who === "user" ? "You" : "V";
  const body = document.createElement("div");
  const name = document.createElement("b");
  name.textContent = who === "user" ? "You" : "Vani's replica";
  const p = document.createElement("p");
  p.textContent = text;
  body.append(name, p); wrap.append(avatar, body); messages.append(wrap);
  messages.scrollTop = messages.scrollHeight;
}
async function sendMessage(value) {
  const message = value.trim(); if (!message) return;
  addMessage(message, "user"); chatInput.value = "";
  try {
    const res = await fetch("/api/chat", {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({message})});
    const data = await res.json();
    addMessage(data.reply || data.error || "Sorry, something went wrong.", "bot");
  } catch { addMessage("I couldn't connect just now. Please try again.", "bot"); }
}
if (chatForm) chatForm.addEventListener("submit", e => {e.preventDefault(); sendMessage(chatInput.value);});
document.querySelectorAll(".suggestion").forEach(b => b.addEventListener("click", () => sendMessage(b.textContent)));
document.querySelectorAll(".nav").forEach(b => b.addEventListener("click", () => {
  document.querySelectorAll(".nav").forEach(n=>n.classList.remove("active")); b.classList.add("active");
  document.getElementById("chat-panel").classList.toggle("hidden", b.dataset.tab !== "chat");
  document.getElementById("draft-panel").classList.toggle("hidden", b.dataset.tab !== "draft");
}));
const draftForm = document.getElementById("draft-form");
if (draftForm) draftForm.addEventListener("submit", async e => {
  e.preventDefault();
  const res = await fetch("/api/draft", {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({
    purpose:document.getElementById("purpose").value,
    details:document.getElementById("details").value,
    tone:document.getElementById("tone").value
  })});
  const data = await res.json();
  document.getElementById("draft-text").textContent = data.draft || data.error || "Could not create draft.";
  document.getElementById("draft-result").classList.remove("hidden");
});
const copyButton = document.getElementById("copy-draft");
if (copyButton) copyButton.addEventListener("click", async () => {
  await navigator.clipboard.writeText(document.getElementById("draft-text").textContent);
  copyButton.textContent = "Copied!";
});
