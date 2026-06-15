const state = {
  pages: [],
  activePage: null,
  filter: "all",
  graphVisible: false,
};

const elements = {
  list: document.querySelector("#page-list"),
  search: document.querySelector("#search-input"),
  pageTitle: document.querySelector("#page-title"),
  pageType: document.querySelector("#page-type"),
  pageStatus: document.querySelector("#page-status"),
  pageUpdated: document.querySelector("#page-updated"),
  pageContent: document.querySelector("#page-content"),
  graphView: document.querySelector("#graph-view"),
  graphSvg: document.querySelector("#graph-svg"),
  chatLog: document.querySelector("#chat-log"),
  askForm: document.querySelector("#ask-form"),
  question: document.querySelector("#question-input"),
};

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function presentationLabel(value) {
  const labels = {
    poster: "poster",
    spotlight: "spotlight",
    highlight: "highlight",
    oral: "oral",
    "not-specified": "발표형식 미공개",
  };
  return labels[value] || value || "발표형식 미공개";
}

function inlineMarkdown(text) {
  return escapeHtml(text)
    .replace(/\[\[([a-z0-9-]+)\]\]/g, '<button class="wiki-link" data-page="$1">$1</button>')
    .replace(/\[([^\]]+)\]\((https?:\/\/[^)]+)\)/g, '<a href="$2" target="_blank" rel="noreferrer">$1</a>')
    .replace(/`([^`]+)`/g, "<code>$1</code>")
    .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
    .replace(/\*([^*]+)\*/g, "<em>$1</em>");
}

function renderMarkdown(markdown) {
  const lines = markdown.split(/\r?\n/);
  const output = [];
  let inList = false;
  let paragraph = [];

  const flushParagraph = () => {
    if (paragraph.length) {
      output.push(`<p>${inlineMarkdown(paragraph.join(" "))}</p>`);
      paragraph = [];
    }
  };
  const closeList = () => {
    if (inList) {
      output.push("</ul>");
      inList = false;
    }
  };

  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (!line) {
      flushParagraph();
      closeList();
      continue;
    }
    if (line.startsWith("### ")) {
      flushParagraph(); closeList();
      output.push(`<h3>${inlineMarkdown(line.slice(4))}</h3>`);
    } else if (line.startsWith("## ")) {
      flushParagraph(); closeList();
      output.push(`<h2>${inlineMarkdown(line.slice(3))}</h2>`);
    } else if (line.startsWith("# ")) {
      flushParagraph(); closeList();
      output.push(`<h1>${inlineMarkdown(line.slice(2))}</h1>`);
    } else if (line.startsWith("> ")) {
      flushParagraph(); closeList();
      output.push(`<blockquote>${inlineMarkdown(line.slice(2))}</blockquote>`);
    } else if (line.startsWith("- ")) {
      flushParagraph();
      if (!inList) { output.push("<ul>"); inList = true; }
      output.push(`<li>${inlineMarkdown(line.slice(2))}</li>`);
    } else if (line === "---") {
      flushParagraph(); closeList(); output.push("<hr>");
    } else {
      paragraph.push(line);
    }
  }
  flushParagraph();
  closeList();
  return output.join("\n");
}

async function api(path, options) {
  const response = await fetch(path, options);
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  return response.json();
}

async function initialize() {
  const [pageData, status] = await Promise.all([api("/api/pages"), api("/api/status")]);
  state.pages = pageData.pages;
  document.querySelector("#page-count").textContent = `${status.page_count} pages`;
  document.querySelector("#validation").textContent = status.validation_ok ? "validate OK" : "validate error";
  document.querySelector("#validation").className = status.validation_ok ? "ok" : "error";
  document.querySelector("#agent-mode").textContent = status.agent_mode;
  renderPageList();
  await showPage("index-home");
}

function renderPageList(pages = state.pages) {
  const query = elements.search.value.trim().toLowerCase();
  const filtered = pages.filter((page) => {
    if (state.filter !== "all" && page.type !== state.filter) return false;
    if (!query) return true;
    return [
      page.title,
      ...(page.tags || []),
      page.venue || "",
      page.year || "",
      page.track || "",
      page.presentation_type || "",
    ]
      .join(" ").toLowerCase().includes(query);
  });
  const groups = new Map();
  for (const page of filtered) {
    const group = page.type === "paper" ? `PAPERS · ${page.year || ""}` :
      page.type === "concept" ? "CONCEPTS" : "INDEX";
    if (!groups.has(group)) groups.set(group, []);
    groups.get(group).push(page);
  }
  elements.list.innerHTML = "";
  const order = [...groups.keys()].sort((a, b) => {
    if (a === "INDEX") return -1;
    if (b === "INDEX") return 1;
    if (a === "CONCEPTS") return -1;
    if (b === "CONCEPTS") return 1;
    return b.localeCompare(a);
  });
  for (const group of order) {
    const title = document.createElement("div");
    title.className = "group-title";
    title.textContent = group;
    elements.list.append(title);
    for (const page of groups.get(group).sort((a, b) => a.title.localeCompare(b.title))) {
      const button = document.createElement("button");
      button.className = `page-item${state.activePage === page.id ? " active" : ""}`;
      button.dataset.page = page.id;
      button.dataset.type = page.type;
      const sub = page.type === "paper"
        ? `${page.venue} · ${page.tier} · ${presentationLabel(page.presentation_type)}`
        : page.type;
      button.innerHTML = `<span class="bullet"></span><span><span>${escapeHtml(page.title)}</span><span class="page-sub">${escapeHtml(sub)}</span></span>`;
      button.addEventListener("click", () => showPage(page.id));
      elements.list.append(button);
    }
  }
}

async function showPage(pageId) {
  const page = await api(`/api/page?id=${encodeURIComponent(pageId)}`);
  state.activePage = page.id;
  state.graphVisible = false;
  elements.pageContent.classList.remove("hidden");
  elements.graphView.classList.add("hidden");
  elements.pageTitle.textContent = page.title;
  elements.pageType.textContent = page.type;
  elements.pageStatus.textContent = page.status;
  const meta = [
    page.year,
    page.venue,
    page.track,
    page.tier,
    page.type === "paper" ? presentationLabel(page.presentation_type) : "",
  ].filter(Boolean).join(" · ");
  elements.pageUpdated.textContent = `${meta ? `${meta} · ` : ""}updated ${page.updated_at || ""}`;
  elements.pageContent.innerHTML = renderMarkdown(page.body);
  elements.pageContent.querySelectorAll("[data-page]").forEach((link) => {
    link.addEventListener("click", () => showPage(link.dataset.page));
  });
  renderPageList();
  document.querySelector(".content-pane").scrollTop = 0;
}

function appendMessage(role, markdown) {
  const wrapper = document.createElement("div");
  wrapper.className = `message ${role}`;
  if (role === "assistant") {
    wrapper.innerHTML = `<div class="avatar">W</div><div class="bubble">${renderMarkdown(markdown)}</div>`;
  } else {
    wrapper.innerHTML = `<div class="bubble">${escapeHtml(markdown)}</div>`;
  }
  elements.chatLog.append(wrapper);
  elements.chatLog.scrollTop = elements.chatLog.scrollHeight;
}

function appendEvidence(evidence) {
  if (!evidence?.length) return;
  const wrapper = document.createElement("div");
  wrapper.className = "evidence";
  for (const item of evidence) {
    const button = document.createElement("button");
    const presentation = item.type === "paper"
      ? ` · ${presentationLabel(item.presentation_type)}`
      : "";
    button.textContent = `${item.title} · ${item.year || ""} ${item.venue || item.type}${presentation}`;
    button.addEventListener("click", () => showPage(item.id));
    wrapper.append(button);
  }
  elements.chatLog.append(wrapper);
}

async function ask(question) {
  appendMessage("user", question);
  const submit = elements.askForm.querySelector("button");
  submit.disabled = true;
  elements.question.value = "";
  try {
    const result = await api("/api/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }),
    });
    appendMessage("assistant", result.answer);
    appendEvidence(result.evidence);
    document.querySelector("#agent-mode").textContent = result.mode;
  } catch (error) {
    appendMessage("assistant", `질문 처리 중 오류가 발생했습니다: ${error.message}`);
  } finally {
    submit.disabled = false;
    elements.question.focus();
  }
}

async function showGraph() {
  if (state.graphVisible) {
    await showPage(state.activePage || "index-home");
    return;
  }
  state.graphVisible = true;
  elements.pageContent.classList.add("hidden");
  elements.graphView.classList.remove("hidden");
  elements.pageTitle.textContent = "Wiki Relationship Graph";
  elements.pageType.textContent = "graph";
  elements.pageStatus.textContent = "generated";
  elements.pageUpdated.textContent = "concept ↔ paper relationships";
  document.querySelector(".content-pane").scrollTop = 0;
  const graph = await api("/api/graph");
  renderGraph(graph);
}

function renderGraph(graph) {
  const svg = elements.graphSvg;
  svg.innerHTML = "";
  const width = 1000, height = 720;
  const concepts = graph.nodes.filter((node) => node.type === "concept");
  const papers = graph.nodes.filter((node) => node.type === "paper");
  const indexNodes = graph.nodes.filter((node) => node.type === "index");
  const positions = new Map();

  concepts.forEach((node, index) => {
    const angle = (Math.PI * 2 * index) / concepts.length - Math.PI / 2;
    positions.set(node.id, { x: 500 + Math.cos(angle) * 190, y: 350 + Math.sin(angle) * 190 });
  });
  papers.forEach((node, index) => {
    const angle = (Math.PI * 2 * index) / papers.length - Math.PI / 2;
    const radius = 310 + (index % 2) * 25;
    positions.set(node.id, { x: 500 + Math.cos(angle) * radius, y: 350 + Math.sin(angle) * radius });
  });
  indexNodes.forEach((node) => positions.set(node.id, { x: 500, y: 350 }));

  const ns = "http://www.w3.org/2000/svg";
  for (const edge of graph.edges) {
    const source = positions.get(edge.source), target = positions.get(edge.target);
    if (!source || !target) continue;
    const line = document.createElementNS(ns, "line");
    line.setAttribute("x1", source.x); line.setAttribute("y1", source.y);
    line.setAttribute("x2", target.x); line.setAttribute("y2", target.y);
    line.setAttribute("class", "graph-edge");
    svg.append(line);
  }
  for (const node of graph.nodes) {
    const position = positions.get(node.id);
    if (!position) continue;
    const group = document.createElementNS(ns, "g");
    group.setAttribute("class", "graph-node");
    group.setAttribute("transform", `translate(${position.x} ${position.y})`);
    const circle = document.createElementNS(ns, "circle");
    const radius = node.type === "index" ? 14 : node.type === "concept" ? 10 : 5;
    const fill = node.type === "index" ? "#e9bc61" : node.type === "concept" ? "#5ed6c4" : "#66a5ff";
    circle.setAttribute("r", radius); circle.setAttribute("fill", fill);
    const text = document.createElementNS(ns, "text");
    text.setAttribute("x", radius + 5); text.setAttribute("y", "4");
    text.textContent = node.type === "paper" ? `${node.year} ${node.venue}` : node.label.slice(0, 28);
    group.append(circle, text);
    group.addEventListener("click", () => showPage(node.id));
    svg.append(group);
  }
}

elements.search.addEventListener("input", () => renderPageList());
document.querySelectorAll(".chip").forEach((chip) => chip.addEventListener("click", () => {
  document.querySelectorAll(".chip").forEach((item) => item.classList.remove("active"));
  chip.classList.add("active");
  state.filter = chip.dataset.filter;
  renderPageList();
}));
document.querySelector("#graph-button").addEventListener("click", showGraph);
elements.askForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const question = elements.question.value.trim();
  if (question) ask(question);
});
elements.question.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    elements.askForm.requestSubmit();
  }
});
document.querySelectorAll(".suggestions button").forEach((button) => {
  button.addEventListener("click", () => ask(button.textContent));
});
document.querySelector("#clear-chat").addEventListener("click", () => {
  elements.chatLog.innerHTML = "";
  appendMessage("assistant", "대화를 초기화했습니다. 다음 질문도 Wiki 검색부터 시작합니다.");
});
document.addEventListener("keydown", (event) => {
  if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
    event.preventDefault();
    elements.search.focus();
  }
});

initialize().catch((error) => {
  elements.pageContent.innerHTML = `<p>초기화 실패: ${escapeHtml(error.message)}</p>`;
});
