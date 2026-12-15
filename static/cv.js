// ===== Helpers =====
const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

const store = {                       // localStorage แบบปลอดภัย (บางเบราว์เซอร์ปิดไว้)
  get(key, fallback) {
    try { const v = localStorage.getItem(key); return v === null ? fallback : JSON.parse(v); }
    catch { return fallback; }
  },
  set(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch { /* ignore */ }
  },
};

function toast(msg) {
  const t = $("#toast");
  t.textContent = msg;
  t.hidden = false;
  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => (t.hidden = true), 2200);
}

let cvData = null;   // ข้อมูลที่ดึงจาก Flask API

// ===== 1) ดึงข้อมูลจาก Flask: /api/ThanapongCV =====
async function loadCV() {
  try {
    const res = await fetch("/api/ThanapongCV");
    cvData = await res.json();

    $("#glance").textContent =
      `${cvData.experience.length} roles · ${cvData.education.length} degrees · ${cvData.skills.length} skills`;

    const stats = [
      ["Current roles", cvData.experience.length],
      ["Degrees", cvData.education.length],
      ["Skills", cvData.skills.length],
      ["Courses taught", cvData.courses.length],
      ["Collaborations", cvData.collaborations.length],
      ["Honors", cvData.honors.length],
    ];
    $("#stats").innerHTML = stats.map(([k, v]) => `<li><span>${k}</span><b>${v}</b></li>`).join("");
  } catch (err) {
    $("#glance").textContent = "";
    $("#stats").innerHTML = `<li class="muted small">Could not load data</li>`;
    console.error(err);
  }
}

// ===== 2) About: see more / see less =====
function setupAbout() {
  const text = $("#aboutText");
  const btn = $("#aboutToggle");
  btn.addEventListener("click", () => {
    const collapsed = text.classList.toggle("collapsed");
    btn.textContent = collapsed ? "…see more" : "see less";
  });
}

// ===== 3) Contact modal =====
function setupContact() {
  const modal = $("#contactModal");
  const list = $("#contactList");
  const labels = { email: "Email", website: "Website", google_scholar: "Google Scholar", github: "GitHub" };

  const open = (e) => {
    e?.preventDefault();
    const contact = (cvData && cvData.contact) || {};
    const items = Object.entries(contact).filter(([, v]) => v);
    const profile = `<li><strong>Profile</strong><a class="link" href="${location.href}">${location.href}</a></li>`;
    list.innerHTML = profile + items.map(([k, v]) => {
      const href = k === "email" ? `mailto:${v}` : v;
      return `<li><strong>${labels[k] || k}</strong><a class="link" href="${href}" target="_blank">${v}</a></li>`;
    }).join("");
    if (!items.length) {
      list.innerHTML += `<li class="muted small">Add email / website in CV["contact"] in myfirstflask.py</li>`;
    }
    modal.hidden = false;
  };
  const close = () => (modal.hidden = true);

  $("#openContact").addEventListener("click", open);
  $("#contactBtn").addEventListener("click", open);
  $("#closeContact").addEventListener("click", close);
  modal.addEventListener("click", (e) => { if (e.target === modal) close(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") close(); });
}

// ===== 4) Skill endorsements (จำไว้ในเบราว์เซอร์) =====
function setupEndorse() {
  const saved = store.get("endorsed", {});
  $$(".skill").forEach((li) => {
    const name = li.dataset.skill;
    const btn = $(".endorse", li);
    const count = $(".count", li);
    const render = () => {
      const on = !!saved[name];
      btn.setAttribute("aria-pressed", on);
      count.textContent = on ? 1 : 0;
    };
    btn.addEventListener("click", () => {
      saved[name] = !saved[name];
      store.set("endorsed", saved);
      render();
      if (saved[name]) toast(`You endorsed ${name}`);
    });
    render();
  });
}

// ===== 5) Search: ค้นหาข้อความใน CV =====
function setupSearch() {
  const box = $("#searchBox");
  const items = $$("[data-search]");
  box.addEventListener("input", () => {
    const q = box.value.trim().toLowerCase();
    let first = null;
    items.forEach((el) => {
      const match = q && el.textContent.toLowerCase().includes(q);
      el.classList.toggle("hit", !!match);
      el.classList.toggle("dim", !!q && !match);
      if (match && !first) first = el;
    });
    box.dataset.first = first ? "1" : "";
    box._first = first;
  });
  box.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && box._first) box._first.scrollIntoView({ behavior: "smooth", block: "center" });
    if (e.key === "Escape") { box.value = ""; box.dispatchEvent(new Event("input")); }
  });
}

// ===== 6) เมนูด้านบน: ไฮไลต์ section ที่กำลังดูอยู่ =====
function setupNavHighlight() {
  const links = $$(".nav a.nav-item");
  const sections = links.map((a) => $(a.getAttribute("href"))).filter(Boolean);
  const obs = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (en.isIntersecting) {
        links.forEach((a) => a.classList.toggle("active", a.getAttribute("href") === "#" + en.target.id));
      }
    });
  }, { rootMargin: "-40% 0px -55% 0px" });
  sections.forEach((s) => obs.observe(s));
}

// ===== 7) Dark mode / Print / Copy link =====
function setupButtons() {
  if (store.get("dark", false)) document.body.classList.add("dark");
  $("#themeToggle").addEventListener("click", () => {
    const dark = document.body.classList.toggle("dark");
    store.set("dark", dark);
  });

  $("#printBtn").addEventListener("click", () => window.print());

  $("#profileUrl").textContent = location.href;
  $("#shareBtn").addEventListener("click", async () => {
    try { await navigator.clipboard.writeText(location.href); toast("Link copied"); }
    catch { toast(location.href); }
  });
}

document.addEventListener("DOMContentLoaded", () => {
  loadCV();
  setupAbout();
  setupContact();
  setupEndorse();
  setupSearch();
  setupNavHighlight();
  setupButtons();
});
