// SXMossKB —— ComfyUI 前端插件（节点 mosskb）
// 严格按参考截图渲染：
//   控制行：语言 / 随机提示词 / 连接分隔符（按要求已移除 seed 与两个生成后控制）
//   文本框：lora_trigger（带 ✨）
//   16 个分类行：「◀ 分类名 ……… 子类 / 条目名 ▶」深色胶囊行
//   行值为「无」；点击分类行弹出搜索面板选择条目。
//   只有开启「随机提示词」时，值为「无」的行才会随机；手动选择的行不会被随机覆盖。
//   例外：「胸罩」「内裤」不参与随机 —— 开启随机时这两行仍只按手动选择输出，
//         手动为「无」则该行不输出，也不回写显示。
import { app } from "../../scripts/api.js";
import { LGraphCanvas } from "../../scripts/litegraph.js";
const ROWS = ["人种", "年龄", "全身服装", "上衣", "下装", "鞋子", "丝袜", "胸罩",
             "内裤", "场景", "角度", "镜头", "发型", "表情", "状态", "长短"];
const NO_RANDOM = ["胸罩", "内裤"];   // 不参与随机的行
const NONE_VALUE = "无";
const TEXT_FIELD = "lora_trigger";

const BG = "#12303f", BORDER = "#435864", NAME = "#9fb3c0", VAL = "#ffffff", ARROW = "#6f8694";

const CSS = `
.sx-pop{position:fixed;z-index:10000;width:380px;max-height:420px;background:#12242e;
  border:1px solid #3a4c57;border-radius:10px;padding:10px;display:none;
  box-shadow:0 10px 26px rgba(0,0,0,.5);color:#dfe6ea;font-size:12px}
.sx-pop.open{display:block}
.sx-pop input{width:100%;box-sizing:border-box;background:#0d1a22;border:1px solid #3a4c57;
  border-radius:8px;padding:6px;color:#e6eef2;font-size:12px}
.sx-list{max-height:320px;overflow:auto;margin-top:6px}
.sx-item{padding:6px 8px;border-radius:6px;cursor:pointer;line-height:1.5;word-break:break-all}
.sx-item:hover{background:#1d3b4c}
.sx-item.special{color:#cfe2ec;font-weight:600}
.sx-item.subhead{color:#8fb0be;cursor:default}
.sx-item .cnt{float:right;color:#7d939f}
.sx-empty{color:#7d939f;padding:8px}
`;

let DATA = null, injected = false;
function injectStyle() {
  if (injected) return;
  const el = document.createElement("style");
  el.textContent = CSS;
  document.head.appendChild(el);
  injected = true;
}
function esc(s) {
  return String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
}
function isMosskb(node) {
  const t = String(node && node.type || "").toLowerCase();
  return t === "mosskb" || t === "sxmosskb";
}
async function loadData() {
  if (DATA) return DATA;
  try {
    const base = (window.api && window.api.api_base) || "";
    const r = await fetch(base + "/sxmosskb/presets");
    DATA = await r.json();
  } catch (e) { console.warn("[SXMossKB] presets load failed:", e); DATA = {}; }
  return DATA;
}
function catKey(label) {
  if (label === "全身服装") return "全身服装";
  if (label === "年龄") return "年龄选项";
  return label + "选项";
}

const pop = document.createElement("div");
pop.className = "sx-pop";
pop.innerHTML = `<input placeholder="搜索条目（留空显示前 200 条）"><div class="sx-list"></div>`;
document.body.appendChild(pop);

function openSearch(node, label, x, y) {
  const cat = (DATA || {})[catKey(label)] || {};
  const input = pop.querySelector("input");
  const list = pop.querySelector(".sx-list");
  input.value = "";
  const render = () => {
    const q = input.value.trim().toLowerCase();
    const html = [`<div class="sx-item special" data-v="${NONE_VALUE}">无</div>`];
    let shown = 0;
    // 每个子类单独限额，避免靠后的子类（如「深V礼服-开衩至腹部处」）被整体上限截断
    const perSub = q ? 60 : 12;
    for (const [sub, items] of Object.entries(cat)) {
      const matched = items.filter(it => !q ||
        sub.toLowerCase().includes(q) || it.name.toLowerCase().includes(q) ||
        it.zh.toLowerCase().includes(q) || it.en.toLowerCase().includes(q));
      if (!matched.length) continue;
      html.push(`<div class="sx-item subhead">${esc(sub)} <span class="cnt">${items.length}</span></div>`);
      for (const it of matched.slice(0, perSub)) {
        html.push(`<div class="sx-item" data-v="${esc(`${sub} / ${it.name}`)}">${esc(sub)} / ${esc(it.name)}</div>`);
        shown++;
      }
    }
    list.innerHTML = shown ? html.join("") : `<div class="sx-empty">无匹配</div>`;
  };
  input.oninput = render;
  list.onclick = (e) => {
    const v = e.target.getAttribute("data-v");
    if (!v) return;
    const w = (node.widgets || []).find(w => w.name === label);
    if (w) w.value = v;
    pop.classList.remove("open");
    node.setDirtyCanvas(true, true);
  };
  render();
  pop.style.left = Math.max(8, Math.min(x, window.innerWidth - 400)) + "px";
  pop.style.top = Math.min(y, window.innerHeight - 440) + "px";
  pop.classList.add("open");
}

function rr(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}

// 自定义绘制（保留 litegraph 原生命中测试与编辑能力）
function patchWidgets(node) {
  (node.widgets || []).forEach(w => {
    if (w.__sxpatched) return;
    w.__sxpatched = true;
    const orig = w.draw;
    w.draw = function (ctx, node, ds, lgraph, canvas) {
      if (!isMosskb(node)) return orig.call(this, ctx, node, ds, lgraph, canvas);
      const x = node.pos[0] + 5, y = this.y;
      const width = node.size[0] - 10;
      if (w.name === TEXT_FIELD) {
        const h = Math.max(56, (this.options && this.options.rows ? this.options.rows * 18 : 56));
        rr(ctx, x, y, width, h, 10);
        ctx.fillStyle = BG; ctx.fill();
        ctx.strokeStyle = BORDER; ctx.lineWidth = 1; ctx.stroke();
        ctx.font = "12px ui-monospace, Consolas, monospace";
        const lines = String(this.value || "").split("\n").slice(0, 6);
        ctx.fillStyle = lines.length ? VAL : "#7d939f";
        if (!lines.length) { ctx.fillText("{ }", x + 8, y + 18); }
        lines.forEach((ln, i) => ctx.fillText(ln, x + 8, y + 18 + i * 18));
        ctx.fillStyle = ARROW; ctx.fillText("✨", x + width - 18, y + h - 10);
        return;
      }
      rr(ctx, x, y, width, 22, 11);
      ctx.fillStyle = BG; ctx.fill();
      ctx.strokeStyle = BORDER; ctx.lineWidth = 1; ctx.stroke();
      ctx.fillStyle = NAME; ctx.font = "12px sans-serif";
      const noRandom = NO_RANDOM.includes(w.name);
      ctx.fillText("◀ " + w.name + (noRandom ? "（不随机）" : ""), x + 8, y + 15);
      ctx.fillStyle = VAL; ctx.textAlign = "right";
      const val = String(this.value === undefined ? NONE_VALUE : this.value);
      const short = val.length > 30 ? val.slice(0, 30) + "…" : val;
      ctx.fillText(short, x + width - 24, y + 15);
      ctx.fillText("▶", x + width - 10, y + 15);
      ctx.textAlign = "left";
    };
  });
}

// 分类行点击 → 搜索弹窗（条目数千，原生下拉不可用）
const origMouseDown = LGraphCanvas.prototype.processMouseDown;
LGraphCanvas.prototype.processMouseDown = function (e) {
  if (this.graph && this.graph.searchNodeAndWidgetFromPos && this.ds) {
    const gx = ((e.offsetX !== undefined ? e.offsetX : e.clientX) - this.ds.offset[0]) / this.ds.scale;
    const gy = ((e.offsetY !== undefined ? e.offsetY : e.clientY) - this.ds.offset[1]) / this.ds.scale;
    const hit = this.graph.searchNodeAndWidgetFromPos(gx, gy);
    const node = hit && hit[0], w = hit && hit[1];
    if (node && isMosskb(node) && w && ROWS.includes(w.name)) {
      loadData().then(() => openSearch(node, w.name, e.clientX, e.clientY));
      return;
    }
  }
  return origMouseDown.call(this, e);
};

// 开启随机时：手动选择不生效，执行后把实际使用的条目回写到所有行显示
// 关闭随机时：行显示即输入，不回写
app.addEventListener("executionExecuted", async (e) => {
  await loadData();
  const detail = e.detail || {};
  const graph = app.graph;
  if (!graph) return;
  graph.nodes.forEach(n => {
    if (!isMosskb(n)) return;
    const rand = (n.widgets || []).find(w => w.name === "随机提示词");
    if (!rand || String(rand.value) !== "开启") return;
    const ui = (detail.ui && detail.ui[n.id]) || null;
    if (!ui) return;
    (n.widgets || []).forEach(w => {
      if (ROWS.includes(w.name) && ui[w.name]) w.value = ui[w.name];
    });
    n.setDirtyCanvas(true, true);
  });
});

app.addEventListener("nodeCreated", (node) => {
  if (!isMosskb(node)) return;
  injectStyle();
  patchWidgets(node);
});
