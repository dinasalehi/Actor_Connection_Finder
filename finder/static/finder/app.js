const labelToId = new Map();
const statusEl = document.getElementById("status");
const resultEl = document.getElementById("result");
const goBtn = document.getElementById("go");

function setStatus(text, isError = false) {
  statusEl.textContent = text;
  statusEl.className = isError ? "error" : "";
}

async function loadActors() {
  setStatus("Loading actors...");
  try {
    const actors = await (await fetch("/api/actors")).json();
    const list = document.getElementById("actors");
    const frag = document.createDocumentFragment();
    for (const a of actors) {
      const label = `${a.name} (${a.birth}) #${a.id}`;
      labelToId.set(label, a.id);
      const opt = document.createElement("option");
      opt.value = label;
      frag.appendChild(opt);
    }
    list.appendChild(frag);
    setStatus("");
  } catch (e) {
    setStatus("Could not load the actor list. Is the server running?", true);
  }
}

function render(data) {
  resultEl.textContent = "";
  const meta = document.createElement("p");
  meta.className = "meta";
  meta.innerHTML = `<span>Steps <strong>${data.degrees}</strong></span><span>Search time <strong>${data.ms} ms</strong></span>`;
  resultEl.appendChild(meta);

  const line = document.createElement("ol");
  line.className = "timeline";
  data.nodes.forEach((node, i) => {
    const actor = document.createElement("li");
    actor.className = "actor";
    actor.innerHTML = '<i class="dot"></i>';
    const name = document.createElement("b");
    name.textContent = node.name;
    actor.appendChild(name);
    line.appendChild(actor);

    if (i < data.steps.length) {
      const step = data.steps[i];
      const film = document.createElement("li");
      film.className = "film";
      const pill = document.createElement("span");
      pill.textContent = step.title;
      const year = document.createElement("small");
      year.textContent = step.year;
      film.append(pill, year);
      line.appendChild(film);
    }
  });
  resultEl.appendChild(line);
}

document.getElementById("form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const source = labelToId.get(document.getElementById("source").value);
  const target = labelToId.get(document.getElementById("target").value);
  const algorithm = document.querySelector("input[name=algorithm]:checked").value;

  resultEl.textContent = "";
  if (!source || !target) {
    setStatus("Choose both actors from the suggestions list.", true);
    return;
  }
  goBtn.disabled = true;
  setStatus("Searching...");
  try {
    const params = new URLSearchParams({ source, target, algorithm });
    const res = await fetch("/api/path?" + params);
    if (!res.ok && res.status !== 400) {
      setStatus(`Server error (${res.status}). Check the terminal for details.`, true);
      return;
    }
const data = await res.json();
    if (!res.ok) setStatus(data.error || "Something went wrong.", true);
    else if (!data.found) setStatus("No connection found between these actors.");
    else if (data.degrees === 0) setStatus("Both fields are the same actor.");
    else { setStatus(""); render(data); }
  } catch (e) {
    setStatus("Could not reach the server.", true);
  } finally {
    goBtn.disabled = false;
  }
});

loadActors();
