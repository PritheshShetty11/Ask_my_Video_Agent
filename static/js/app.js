const $ = id => document.getElementById(id);
let mode = "url", file = null, jobId = null, data = {};

function select(group, button) {
  group.querySelectorAll("button").forEach(b => b.classList.toggle("on", b === button));
}
function showError(msg) { $("error").textContent = msg; $("error").hidden = !msg; }

async function api(url, options) {
  const res = await fetch(url, options);
  const body = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(body.error || `Server error (${res.status})`);
  return body;
}

$("modes").onclick = e => {
  const b = e.target.closest("button"); if (!b) return;
  mode = b.dataset.mode; select($("modes"), b);
  $("urlBox").hidden = mode !== "url"; $("drop").hidden = mode !== "file";
  showError("");
};

function setFile(f) { file = f || null; $("fileName").textContent = f ? f.name : "Drag a file here, or click to choose"; }
$("file").onchange = e => setFile(e.target.files[0]);
["dragover", "dragleave", "drop"].forEach(type => $("drop").addEventListener(type, e => {
  e.preventDefault();
  $("drop").classList.toggle("over", type === "dragover");
  if (type === "drop") setFile(e.dataTransfer.files[0]);
}));
// Stop a file dropped outside the box from replacing the page.
["dragover", "drop"].forEach(t => window.addEventListener(t, e => e.preventDefault()));

$("form").onsubmit = async e => {
  e.preventDefault(); showError("");
  const url = $("url").value.trim();
  if (mode === "url" && !url) return showError("Paste a YouTube link first.");
  if (mode === "file" && !file) return showError("Choose a file first.");
  const form = new FormData();
  form.append("mode", mode);
  form.append("language", $("language").value);
  mode === "url" ? form.append("url", url) : form.append("file", file);

  $("submit").disabled = true; $("results").hidden = true; $("progress").hidden = false;
  const start = Date.now();
  const tick = setInterval(() => {
    const s = Math.floor((Date.now() - start) / 1000);
    $("progress").textContent = `Processing your video. ${Math.floor(s / 60)}m ${s % 60}s so far. Keep this tab open.`;
  }, 1000);
  $("progress").textContent = "Sending your video...";
  try {
    const { job_id } = await api("/api/process", { method: "POST", body: form });
    let job;
    do {
      await new Promise(r => setTimeout(r, 2000));
      job = await api(`/api/jobs/${job_id}`);
    } while (job.status === "queued" || job.status === "processing");
    if (job.status === "error") throw new Error(job.error);
    jobId = job_id; show(job.result);
  } catch (err) {
    showError(err.message);
  } finally {
    clearInterval(tick); $("progress").hidden = true; $("submit").disabled = false;
  }
};

// Text from the model is only ever inserted as text, never as HTML.
function asText(v) {
  if (Array.isArray(v)) return v.map(x => "- " + asText(x)).join("\n");
  if (v && typeof v === "object") return Object.entries(v).map(([k, x]) => `${k}: ${asText(x)}`).join("\n");
  return String(v ?? "");
}
function render(el, value) {
  el.replaceChildren(); let list = null;
  asText(value).replace(/\*\*/g, "").split("\n").forEach(line => {
    const t = line.trim(); if (!t) return;
    const item = t.match(/^(?:[-*•]|\d+[.)])\s+(.*)/), head = t.match(/^#+\s*(.*)/);
    const node = document.createElement(item ? "li" : head ? "h3" : "p");
    node.textContent = item ? item[1] : head ? head[1] : t;
    if (!item) { list = null; el.append(node); return; }
    if (!list) { list = document.createElement("ul"); el.append(list); }
    list.append(node);
  });
}
function show(result) {
  data = result;
  $("title").textContent = asText(result.title);
  $("transcript").textContent = result.transcript;
  ["summary", "action_items", "key_decisions", "open_questions"].forEach(k => render($(k), result[k]));
  $("chat").replaceChildren(); bubble("Ask me anything about this video.");
  $("results").hidden = false;
  $("results").scrollIntoView({ behavior: "smooth" });
}

$("tabs").onclick = e => {
  const b = e.target.closest("button"); if (!b) return;
  select($("tabs"), b);
  document.querySelectorAll(".panel").forEach(p => p.hidden = p.id !== b.dataset.tab);
};
document.querySelectorAll("[data-copy]").forEach(b => b.onclick = async () => {
  const label = b.textContent;
  try { await navigator.clipboard.writeText(asText(data[b.dataset.copy])); b.textContent = "Copied"; }
  catch { b.textContent = "Copy failed"; }
  setTimeout(() => b.textContent = label, 1500);
});
$("download").onclick = () => {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([data.transcript], { type: "text/plain" }));
  a.download = "transcript.txt"; a.click(); URL.revokeObjectURL(a.href);
};

function bubble(text, user) {
  const p = document.createElement("p");
  p.className = "bubble" + (user ? " user" : ""); p.textContent = text;
  $("chat").append(p); $("chat").scrollTop = $("chat").scrollHeight;
  return p;
}
$("ask").onsubmit = async e => {
  e.preventDefault();
  const question = $("question").value.trim(), button = e.target.querySelector("button");
  if (!question || button.disabled) return;
  bubble(question, true); $("question").value = ""; button.disabled = true;
  const reply = bubble("Thinking...");
  try {
    const { answer } = await api("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ job_id: jobId, question }) });
    reply.textContent = answer;
  } catch (err) { reply.textContent = err.message; reply.classList.add("error"); }
  button.disabled = false; $("chat").scrollTop = $("chat").scrollHeight;
};
