"use strict";
/* TeX Guide: trang tĩnh, định tuyến bằng dấu #. Dữ liệu ở data/*.js, mỗi tệp gọi GUIDE.put và chỉ nạp khi cần. */
const GUIDE = { data: {}, put(name, value) { this.data[name] = value; } };
const $ = (q, root = document) => root.querySelector(q);
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const waiting = {};
function load(name) {
  if (GUIDE.data[name]) return Promise.resolve(GUIDE.data[name]);
  return waiting[name] ??= new Promise((done, fail) => {
    const tag = document.createElement("script");
    tag.src = `data/${name}.js`;
    tag.onload = () => done(GUIDE.data[name]);
    tag.onerror = () => { delete waiting[name]; fail(new Error(`không tải được data/${name}.js`)); };
    document.head.append(tag);
  });
}

/* Tô màu mã TeX: chú thích, lệnh, tên khóa. */
const tex = (code) => esc(code).replace(/(\\%)|(%.*)|(\\(?:[A-Za-z@_:]+|.))|([A-Za-z][\w-]*)(?=\s*=)/g,
  (all, percent, comment, command, key) => comment ? `<s>${comment}</s>` : command || percent ? `<b>${all}</b>` : `<i>${key}</i>`);
const range = (n) => Array.from({ length: n }, (_, i) => i);
/* Vài trường danh sách được cất thành nhóm {{p}{q}}...: hiện gọn thành p/q, ... */
const compact = (value) => !value?.startsWith("{") ? value : value.replace(/\{\{(-?\d+)\}\{(\d+)\}\}/g, (_, p, q) => `{${q === "1" ? p : `${p}/${q}`}}`).slice(1, -1).replace(/\}\{/g, ", ");
const spoken = (value) => esc(value === "true" ? "có" : value === "false" ? "không" : compact(value));
const first = (text) => esc(text.charAt(0).toUpperCase() + text.slice(1));

const AREAS = [["", "Tổng quan"], ["tinh-toan", "Tính toán"], ["kieu-sach", "Kiểu sách"], ["demo", "Demo"], ["dev", "Nhà phát triển"]];
const href = (...parts) => "#/" + parts.join("/");
const item = (path, label, here) => `<li><a href="#${path}"${path === here ? ' aria-current="page"' : ""}>${esc(label)}</a></li>`;
const group = (title, rows) => rows.length ? `<strong>${esc(title)}</strong><ul>${rows.join("")}</ul>` : "";

function side(area, here) {
  const index = GUIDE.data.index;
  const posts = group("Đọc trước", index.pages.filter((p) => p.area === area).map((p) => item(`/${area}/${p.id}`, p.title, here)));
  let body = posts;
  if (area === "tinh-toan") {
    const now = index.compute.find((p) => p.name === here.split("/")[2]);
    if (now) body += group(now.meaning, now.objects.map((o, i) => item(`/tinh-toan/${now.name}/${o.name}`, o.meaning, here === `/tinh-toan/${now.name}` && !i ? `/tinh-toan/${now.name}/${o.name}` : here)));
    body += group(now ? "Gói khác" : "Các gói", index.compute.filter((p) => p.ready && p !== now).map((p) => item(`/tinh-toan/${p.name}/${p.objects[0].name}`, p.meaning, here)));
    body += group("Tất cả", [item("/tinh-toan", "Danh sách các gói", here)]);
  }
  if (area === "kieu-sach") {
    body += group("Đã có trang riêng", index.styles.filter((s) => s.ready).map((s) => item(`/kieu-sach/${s.id}`, `${String(s.number).padStart(2, "0")} ${s.meaning}`, here)));
    body += group("Tất cả", [item("/kieu-sach", "Tủ 14 kiểu sách", here)]);
  }
  if (area === "demo") body += group("Tài liệu hoàn chỉnh", index.demos.map((d) => item(`/demo/${d.id}`, d.title, here)));
  if (area === "dev") body = group("Hiểu dự án", index.pages.filter((p) => p.area === area).map((p) => item(`/dev/${p.id}`, p.title, here)));
  return `<div class="areas">${areas(area)}</div>${body}`;
}
const areas = (area) => group("Các phần", AREAS.map(([id, label]) => `<li><a href="#/${id}"${id === area ? ' aria-current="page"' : ""}>${label}</a></li>`));

/* --- tổng quan --- */
function home() {
  const { compute, styles, status, plans, book, build } = GUIDE.data.index;
  const objects = compute.reduce((n, p) => n + p.objects.length, 0);
  const number = (value, label) => `<div><dt>${value}</dt><dd>${label}</dd></div>`;
  const covers = ["university-01", "notebook-07", "school-10", "exam-04", "school-13", "exam-05", "school-12", "school-11"]
    .map((key) => styles.find((s) => s.id.startsWith(key))).filter(Boolean);
  const done = (list) => list.filter((x) => x.ready).length;
  return `<section class="hero"><h1>Viết một lần, tính tự động, in thành mười bốn kiểu sách</h1>
<p>Hai thư viện LaTeX: một bên giải toán và vẽ hình, một bên dàn trang sách.</p>
<div class="shelf">${covers.map((s) => `<a href="${s.ready ? href("kieu-sach", s.id) : href("kieu-sach")}" aria-label="${esc(s.meaning)}"><img src="img/cover/${s.id}-1.webp" alt=""></a>`).join("")}</div></section>
<dl class="nums">${number(`${compute.length} gói`, `tính toán, ${objects} loại bài toán`)}${number(`${styles.length} kiểu`, "sách, chung một bộ lệnh")}
${status?.atlas ? number(`${status.atlas.good}/${status.atlas.all}`, "hình đạt kiểm toán học") : number("Chưa có", "báo cáo kiểm hình")}
${status?.style ? number(`${status.style.pages} trang`, "đã so ảnh với bản chuẩn") : number("Chưa có", "báo cáo so ảnh")}</dl>
<div class="doors"><div><h2>Tôi muốn dùng</h2><p>Chọn bài toán, chép mã mẫu và xem kết quả thật ngay bên cạnh.</p><a href="#/tinh-toan/bat-dau">Bắt đầu từ ba bước</a></div>
<div><h2>Xem thành phẩm</h2><p>Một chương sách dựng bằng cả hai thư viện, đổi được kiểu sách.</p><a href="#/demo">Mở demo</a></div>
<div><h2>Tôi muốn sửa mã</h2><p>Một lệnh đi qua những tệp nào, sửa ở đâu, kiểm lại bằng gì.</p><a href="#/dev">Mở phần nhà phát triển</a></div></div>
<section class="band"><h2>Hai thư viện nối với nhau thế nào</h2>
<div class="map"><div><h3>TeX-Compute</h3><ul><li>Giải bài toán, cất kết quả theo tên</li><li>In số ở dạng phân số, căn hoặc thập phân</li><li>Vẽ hình theo vai trò, không gắn cứng màu</li></ul></div>
<div><h3>Tài liệu của bạn</h3><ul><li>Đề bài, lời giải, đáp án dùng chung một phép tính</li><li>Hình tự lấy bảng màu của kiểu sách</li></ul></div>
<div><h3>TeX-Style</h3><ul><li>${styles.length} kiểu sách dùng chung ${book} lệnh Book*</li><li>Đổi kiểu bằng khóa style, đổi màu bằng khóa theme</li><li>Bản học sinh, giáo viên, đáp án từ một tệp</li></ul></div></div>
<p><a href="#/kieu-sach/ket-hop">Cách dùng gói tính toán trong sách</a></p></section>
<section class="band"><h2>Tình trạng kiểm định</h2>${statusTable(status)}</section>
<section class="band"><h2>Kế hoạch của dự án</h2><p>Trạng thái chép từ đầu mỗi tệp kế hoạch.</p><div class="scroll"><table><tr><th>Kế hoạch</th><th>Trạng thái ghi trong tệp</th></tr>
${plans.map((p) => `<tr><td><a href="${p.url}">${esc(p.title.replace(/`/g, ""))}</a></td><td>${esc(p.state)}</td></tr>`).join("")}</table></div>
<p>Riêng app này đang có ${done(compute)}/${compute.length} gói tính toán và ${done(styles)}/${styles.length} kiểu sách.</p></section>`;
}
function statusTable(status) {
  if (!status) return "<p>Chưa đọc được báo cáo CI khi dựng trang này.</p>";
  const { repo } = GUIDE.data.index.build, sha = status.sha;
  const mark = (v) => v === undefined ? "–" : v ? '<span class="ok">Đạt</span>' : '<span class="bad">Lỗi</span>';
  return `<p>Kết quả trên nhánh <code>main</code>, bản <a href="https://github.com/${repo}/commit/${sha}">${sha.slice(0, 7)}</a>.
${status.style ? `Kiểu sách: ${status.style.good}/${status.style.all} gói đạt, ${status.style.docs} tài liệu.` : ""} ${status.atlas ? `Hình vẽ: ${status.atlas.good}/${status.atlas.all} đạt.` : ""}</p>
<div class="scroll"><table><tr><th>Gói tính toán</th><th>pdfTeX</th><th>XeTeX</th><th>LuaTeX</th><th>Đối chiếu toán, ảnh</th></tr>
${Object.entries(status.compute).map(([name, x]) => `<tr><td>${esc(name)}</td>${["pdftex", "xetex", "luatex", "rest"].map((k) => `<td>${mark(x[k])}</td>`).join("")}</tr>`).join("")}</table></div>`;
}

/* --- tính toán --- */
function computeList() {
  return `<h1>Mười gói tính toán</h1><p class="lead">Mỗi gói lo một mảng toán và dùng cùng một cách viết lệnh.</p><ul class="packs">
${GUIDE.data.index.compute.map((p) => `<li><div><h2>${esc(p.meaning)}</h2><p><code>${p.name}</code>, lệnh bắt đầu bằng <code>\\${p.prefix}</code></p></div>
<div>${p.objects.map((o) => `<p class="objs">${p.ready ? `<a href="${href("tinh-toan", p.name, o.name)}">${esc(o.meaning)}</a>` : esc(o.meaning)}</p>`).join("")}${p.ready ? "" : "<p>Trang hướng dẫn đang được viết.</p>"}</div></li>`).join("")}</ul>`;
}
function figure(name, x, theme = "page") {
  const image = x.images[theme];
  if (!image) return '<p class="none">Chưa có kết quả: bản này dựng không qua TeX.</p>';
  return `<img src="img/${name}/${image[0]}" width="${Math.round(image[1] * 1.45)}" height="${Math.round(image[2] * 1.45)}" alt="Kết quả: ${esc(x.title)}" loading="lazy">`;
}
function example(name, x) {
  const themes = Object.keys(x.images).filter((t) => t !== "page");
  const labels = { bw: "đen trắng", default: "mặc định" };
  return `<section class="example" data-example="${name}/${x.key}"><h3>${esc(x.title)}</h3>${x.note ? `<p>${esc(x.note)}</p>` : ""}
<div class="pair"><div><div class="cap"><span>Mã bạn viết</span><button type="button" data-copy>Sao chép</button></div><pre>${tex(x.code)}</pre></div>
<div><div class="cap"><span>Kết quả</span>${themes.length ? `<label>Màu hình <select data-theme><option value="page">như tài liệu</option>${themes.map((t) => `<option value="${t}">${labels[t] || t}</option>`).join("")}</select></label>` : ""}</div>
<div class="out">${figure(name, x)}</div></div></div></section>`;
}
function scenes(name, list) {
  if (!list.length) return "";
  const checked = list.every((x) => x.passed);
  return `<h2>Thêm trường hợp</h2>${checked ? "<p>Các hình này thuộc bộ kiểm tự động và đều đạt ở lần chấm toán học gần nhất trên nhánh main.</p>" : ""}<div class="scenes">
${list.map((x) => `<figure><div class="out">${figure(name, x)}</div><figcaption>${esc(x.title)}</figcaption><details><summary>Xem mã</summary><div class="cap"><span>Mã bạn viết</span><button type="button" data-copy>Sao chép</button></div><pre>${tex(x.code)}</pre></details></figure>`).join("")}</div>`;
}
async function computeObject(name, id) {
  const data = await load(`compute-${name}`), thing = data.objects.find((o) => o.name === id);
  if (!thing) return missing();
  const x = thing.examples[0], p = data.prefix;
  const values = (k) => k.values ? k.values.map((v) => `<code>${esc(v)}</code>`).join(", ") : k.type === "true, false" ? "<code>true</code>, <code>false</code>" : esc(k.type);
  return `<h1>${esc(thing.meaning)}</h1><p class="lead">${esc(thing.intro)}</p>
<p>Lệnh: <code>\\${p}Solve${id}</code>${thing.draw ? `, <code>\\${p}Draw${id}</code>` : ""}. Nạp gói: <code>\\usepackage[draw]{${name}}</code></p>
${thing.examples.map((e) => example(name, e)).join("")}${scenes(name, thing.scenes)}
<h2>Bạn khai gì</h2><div class="scroll"><table><tr><th>Khóa</th><th>Ý nghĩa</th><th>Nhận</th><th>Ví dụ</th></tr>
${thing.keys.map((k) => `<tr><td class="key"><code>${k.key}</code>${k.need ? '<span class="need">bắt buộc</span>' : ""}</td><td>${first(k.about)}${k.idle ? '<span class="need">Thư viện nhận khóa này nhưng chưa dùng tới.</span>' : ""}</td><td class="opt">${values(k)}${k.default !== undefined && k.default !== null ? `; mặc định <code>${esc(k.default)}</code>` : ""}</td><td>${k.idle ? "" : `<code>${k.values && !k.values.includes(k.example) ? esc(k.values[0]) : esc(k.example)}</code>`}</td></tr>`).join("")}</table></div>
<h2>Bạn lấy được gì</h2><p>In bằng <code>\\${p}Print{from=${esc(x.ids[0])}.tên-trường}</code>. Cột cuối là giá trị của ví dụ “${esc(x.title)}”.</p>
<div class="scroll"><table class="fields"><tr><th>Trường</th><th>Ý nghĩa</th><th>Giá trị</th></tr>
${thing.fields.map((f) => `<tr><td class="key"><code>${f.name}</code></td><td>${first(f.about)}${f.fixed ? '<span class="need">Thư viện chưa tính trường này: giá trị luôn như vậy.</span>' : ""}</td><td>${spoken(x.values[f.name]) || '<span class="opt">trống</span>'}</td></tr>`).join("")}</table></div>
<p class="opt">Mã nguồn: ${thing.sources.map((s) => `<a class="src" href="${s.url}">${esc(s.label)}</a>`).join(", ")}</p>`;
}

/* --- kiểu sách --- */
function styleList() {
  return `<h1>Mười bốn kiểu sách</h1><p class="lead">Cùng một văn bản, đổi khóa <code>style</code> là đổi cả cuốn.</p><div class="covers">
${GUIDE.data.index.styles.map((s) => { const card = `<img src="img/cover/${s.id}-1.webp" alt="" loading="lazy"><b>${esc(s.meaning)}</b><small>${esc(s.group)}, ${s.themes.length > 1 ? `${s.themes.length} bảng màu` : "một bảng màu"}</small>`; return `<figure>${s.ready ? `<a href="${href("kieu-sach", s.id)}">${card}</a>` : `${card}<small>Trang riêng đang được viết</small>`}</figure>`; }).join("")}</div>`;
}
const shot = (folder, file, label, big) => `<figure><button type="button" data-zoom="img/${folder}/${file}" aria-label="Phóng to: ${esc(label)}"><img src="img/${folder}/${file}" alt="${esc(label)}"${big ? "" : ' loading="lazy"'}></button><figcaption>${esc(label)}</figcaption></figure>`;
async function stylePage(id, tab = "trang-mau") {
  const s = await load(`style-${id}`), demo = await load(`demo-${GUIDE.data.index.demos[0].id}`), pages = demo.pages[id] || {};
  const extra = s.themes.slice(1), tabs = [["trang-mau", "Trang mẫu"], ...(extra.length ? [["bang-mau", "So bảng màu"]] : []), ["hai-ban", "Học sinh và giáo viên"], ...(s.usage ? [["cach-dung", "Cách dùng"]] : []), ["lenh-rieng", "Lệnh riêng"]];
  const folder = `demo-${demo.id}/${id}`, none = '<p class="none">Chưa có kết quả: bản này dựng không qua TeX.</p>';
  const views = {
    "trang-mau": () => `<p>Bản mẫu dùng đủ các thành phần của kiểu này. Bấm vào trang để phóng to.</p><div class="pages">${s.showcase.map((f, i) => shot(id, f, `Trang ${i + 1}`)).join("")}</div>`,
    "bang-mau": () => !pages.student ? none : `<p>Cùng một chương, chỉ đổi khóa <code>theme</code>. Đồ thị do gói tính toán vẽ và đổi màu theo.</p>${range(pages.student.length).slice(0, 2).map((i) => `<h3>Trang ${i + 1}</h3><div class="pages">${[["student", `${s.themes[0]} (mặc định)`], ...extra.map((t) => [t, t])].map(([v, label]) => pages[v]?.[i] ? shot(folder, pages[v][i], label) : "").join("")}</div>`).join("")}`,
    "hai-ban": () => !pages.student ? none : `<p>Một tệp nguồn, đổi khóa <code>mode</code>.</p>${range(Math.max(pages.student.length, pages.teacher.length)).map((i) => `<div class="pages two">${["student", "teacher"].map((v) => pages[v][i] ? shot(folder, pages[v][i], `${v === "student" ? "Học sinh" : "Giáo viên"}, trang ${i + 1}`) : "<figure></figure>").join("")}</div>`).join("")}`,
    "cach-dung": () => `<div class="body">${s.usage}</div>`,
    "lenh-rieng": () => `<div class="body">${s.api}</div>`,
  };
  const now = views[tab] ? tab : "trang-mau";
  return `<h1>${esc(s.meaning)}</h1><p class="lead"><code>style=${id}</code>, biên dịch bằng ${{ pdflatex: "pdfLaTeX", lualatex: "LuaLaTeX", xelatex: "XeLaTeX" }[s.engine]}. Bảng màu: ${s.themes.map(esc).join(", ")}.</p>
<nav class="tabs" aria-label="Nội dung">${tabs.map(([k, label]) => `<a href="${href("kieu-sach", id, k)}"${k === now ? ' aria-current="page"' : ""}>${label}</a>`).join("")}</nav>${views[now]()}`;
}

/* --- demo --- */
function demoList() {
  return `<h1>Demo</h1><p class="lead">Tài liệu hoàn chỉnh, có mã nguồn để chép.</p><ul class="packs">${GUIDE.data.index.demos.map((d) =>
    `<li><div><h2><a href="${href("demo", d.id)}">${esc(d.title)}</a></h2><p>${d.uses.map((u) => `<code>${esc(u)}</code>`).join(", ")}</p></div><p>${esc(d.about)}</p></li>`).join("")}</ul>`;
}
async function demoPage(id, style, variant = "student") {
  const demo = await load(`demo-${id}`), ready = GUIDE.data.index.styles.filter((s) => s.ready);
  const s = ready.find((x) => x.id === style) || ready[0], pages = demo.pages[s.id]?.[variant];
  const mode = variant === "teacher" ? "teacher" : "student", theme = ["student", "teacher"].includes(variant) ? "" : `,theme=${variant}`;
  const source = demo.source.replace("style=none,mode=student", `style=${s.id},mode=${mode}${theme}`);
  const pick = (label, rows) => `<div class="picks"><span>${label}</span>${rows.map(([to, name, on]) => `<button type="button" data-go="${to}" aria-pressed="${on}">${esc(name)}</button>`).join("")}</div>`;
  const at = (st, v) => `/demo/${id}/${st}/${v}`;
  return `<h1>${esc(demo.title)}</h1><p class="lead">${esc(demo.about)}</p>
${pick("Kiểu sách", ready.map((x) => [at(x.id, mode), x.meaning, x === s]))}
${pick("Bản", [[at(s.id, "student"), "Học sinh", mode === "student"], [at(s.id, "teacher"), "Giáo viên", mode === "teacher"]])}
${mode === "student" && s.themes.length > 1 ? pick("Bảng màu", s.themes.map((t, i) => [at(s.id, i ? t : "student"), t, i ? variant === t : variant === "student"])) : ""}
<div class="demo"><div><div class="cap"><span>${esc(id)}.tex</span><button type="button" data-copy>Sao chép</button></div><pre>${tex(source)}</pre></div>
<div class="pages">${pages ? pages.map((f, i) => shot(`demo-${id}/${s.id}`, f, `Trang ${i + 1}`)).join("") : '<p class="none">Chưa có kết quả: bản này dựng không qua TeX.</p>'}</div></div>`;
}

/* --- bài viết --- */
async function article(id) {
  const page = await load(`page-${id}`), box = document.createElement("div");
  box.innerHTML = page.body;
  for (const node of box.querySelectorAll("example")) {
    const [name, thing] = node.getAttribute("ref").split("/"), data = await load(`compute-${name}`);
    node.outerHTML = example(name, data.objects.find((o) => o.name === thing).examples[0]);
  }
  for (const pre of box.querySelectorAll("pre.tex")) pre.innerHTML = tex(pre.textContent);
  return `<h1>${esc(page.title)}</h1><div class="body">${box.innerHTML}</div>`;
}
const missing = () => '<h1>Không có trang này</h1><p>Địa chỉ có thể đã đổi. <a href="#/">Về trang tổng quan</a></p>';

/* --- định tuyến --- */
async function view(area, rest) {
  const index = GUIDE.data.index, post = index.pages.some((p) => p.area === area && p.id === rest[0]);
  if (post) return article(rest[0]);
  if (area === "tinh-toan") return !rest.length ? computeList() : index.compute.some((p) => p.ready && p.name === rest[0]) ? computeObject(rest[0], rest[1] || index.compute.find((p) => p.name === rest[0]).objects[0].name) : missing();
  if (area === "kieu-sach") return !rest.length ? styleList() : index.styles.some((s) => s.ready && s.id === rest[0]) ? stylePage(...rest) : missing();
  if (area === "demo") return !rest.length ? demoList() : index.demos.some((d) => d.id === rest[0]) ? demoPage(...rest) : missing();
  if (area === "dev" && !rest.length) return article(index.pages.find((p) => p.area === "dev").id);
  return missing();
}
let turn = 0, last = "";
async function route() {
  const mine = ++turn, path = decodeURIComponent(location.hash.slice(1)) || "/", [area = "", ...rest] = path.split("/").slice(1).filter((x, i) => x || !i);
  $("#search").open && $("#search").close();
  $("#zoom").open && $("#zoom").close();
  let page;
  try { page = area ? await view(area, rest) : home(); } catch (error) { page = `<h1>Không mở được trang</h1><p>${esc(error.message)}</p>`; }
  if (mine !== turn) return;
  const app = $("#app"), lead = GUIDE.data.index.pages.find((p) => p.area === "dev").id;
  const here = area === "dev" && !rest.length ? `/dev/${lead}` : `/${[area, ...rest.slice(0, area === "tinh-toan" ? 2 : 1)].filter(Boolean).join("/")}`;
  $("#nav").innerHTML = AREAS.map(([id, label]) => `<a href="#/${id}"${id === area ? ' aria-current="page"' : ""}>${label}</a>`).join("");
  app.innerHTML = area ? `<div class="with-side"><aside class="side" id="side"><div>${side(area, here)}</div></aside><main id="main" tabindex="-1">${page}</main></div>`
    : `<aside class="side home" id="side" hidden><div><div class="areas">${areas("")}</div></div></aside><main id="main" class="wide" tabindex="-1">${page}</main>`;
  for (const pre of app.querySelectorAll(".body pre.tex")) if (!pre.children.length) pre.innerHTML = tex(pre.textContent);
  for (const table of app.querySelectorAll(".body>table")) { const box = document.createElement("div"); box.className = "scroll"; table.replaceWith(box); box.append(table); }
  document.title = area ? `${$("h1", app).textContent} · TeX Guide` : "TeX Guide";
  $("#open-menu").setAttribute("aria-expanded", "false");
  const same = (p) => p.split("/").slice(0, 3).join("/");
  if (same(path) !== same(last)) { scrollTo(0, 0); if (last) $("#main").focus({ preventScroll: true }); }
  last = path;
}

/* --- tìm kiếm --- */
const plain = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d");
let hits = [], chosen = 0;
function search() {
  const words = plain($("#query").value).split(/\s+/).filter(Boolean);
  const score = (row) => { const name = plain(row[1]), all = name + " " + plain(row[2]); return words.every((w) => all.includes(w)) ? (name === words[0] || name === "\\" + words[0] ? 0 : name.startsWith(words[0]) ? 1 : name.includes(words[0]) ? 2 : 3) : -1; };
  hits = words.length ? GUIDE.data.index.search.map((r) => [score(r), r]).filter((x) => x[0] >= 0).sort((a, b) => a[0] - b[0]).slice(0, 30).map((x) => x[1]) : [];
  chosen = 0;
  $("#hits").innerHTML = hits.map((r, i) => `<a href="#${r[3]}" class="${i ? "" : "on"}"><span>${r[0]}</span><div>${r[0] === "Lệnh" || r[0] === "Khóa" ? `<code>${esc(r[1])}</code>` : esc(r[1])}<small>${esc(r[2])}</small></div></a>`).join("")
    || `<p>${words.length ? "Không thấy mục nào. Thử từ ngắn hơn." : "Gõ có dấu hay không dấu đều được."}</p>`;
}
function openSearch() { $("#query").value = ""; search(); $("#search").showModal(); $("#query").focus(); }

/* --- sự kiện chung --- */
document.addEventListener("click", async (event) => {
  const at = (q) => event.target.closest(q);
  let node;
  if ((node = at("[data-copy]"))) {
    const text = $("pre", node.closest(".cap").parentNode).textContent;
    try { await navigator.clipboard.writeText(text); } catch { const area = document.createElement("textarea"); area.value = text; document.body.append(area); area.select(); document.execCommand("copy"); area.remove(); }
    node.textContent = "Đã chép"; setTimeout(() => { node.textContent = "Sao chép"; }, 1500);
  } else if ((node = at("[data-zoom]"))) { $("#zoom img").src = node.dataset.zoom; $("#zoom img").alt = $("img", node).alt; $("#zoom").showModal(); $("#zoom").scrollTop = 0; }
  else if ((node = at("[data-go]"))) location.hash = node.dataset.go;
  else if (at("#open-search")) openSearch();
  else if (at("#close-zoom") || event.target.matches("dialog")) event.target.closest("dialog").close();
  else if (at("#open-menu")) { const open = $("#side").classList.toggle("open"); $("#side").hidden = false; $("#open-menu").setAttribute("aria-expanded", open); scrollTo(0, 0); }
  else if ((node = at("#hits a, #side a")) && node.hash === location.hash) route();
});
document.addEventListener("change", (event) => {
  if (!event.target.matches("[data-theme]")) return;
  const box = event.target.closest("[data-example]"), [name, key] = box.dataset.example.split("/");
  const x = GUIDE.data[`compute-${name}`].objects.flatMap((o) => o.examples).find((e) => e.key === key);
  $(".out", box).innerHTML = figure(name, x, event.target.value);
});
document.addEventListener("keydown", (event) => {
  if (event.key === "/" && !event.target.matches("input,select,textarea") && !$("#search").open) { event.preventDefault(); openSearch(); }
  if (!$("#search").open) return;
  if (event.key === "Enter" && hits[chosen]) { event.preventDefault(); if (location.hash === "#" + hits[chosen][3]) route(); else location.hash = hits[chosen][3]; }
  if (["ArrowDown", "ArrowUp"].includes(event.key) && hits.length) {
    event.preventDefault();
    chosen = (chosen + (event.key === "ArrowDown" ? 1 : hits.length - 1)) % hits.length;
    [...$("#hits").children].forEach((a, i) => { a.classList.toggle("on", i === chosen); if (i === chosen) a.scrollIntoView({ block: "nearest" }); });
  }
});
$("#query").addEventListener("input", search);
addEventListener("hashchange", route);
load("index").then(({ build }) => {
  $("#foot").innerHTML = `Dựng ngày ${build.date.split("-").reverse().join("/")} từ bản <a href="https://github.com/${build.repo}/commit/${build.sha}">${build.sha.slice(0, 7)}</a>. <a href="https://github.com/${build.repo}">Mã nguồn trên GitHub</a>`;
  return route();
}).catch((error) => { $("#main").innerHTML = `<h1>Không mở được app</h1><p>${esc(error.message)}</p>`; });
