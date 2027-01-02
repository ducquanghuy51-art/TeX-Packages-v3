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
    const now = index.compute.find((p) => p.name === here.split("/")[2]), figures = here.startsWith("/tinh-toan/theme-hinh");
    if (figures) {
      body += group("Theme của hình", [["", "Theo kiểu sách"], ["/dung-chung", "Theme ngoài sách"], ["/dong-bo", "Bảng đồng bộ"], ["/sua-theme", "Sửa và thêm theme"]].map(([to, label]) => item(`/tinh-toan/theme-hinh${to}`, label, here)));
      body += group("Từng theme", index.figureThemes.map((t) => item(`/tinh-toan/theme-hinh/${t.id}`, themeTitle(t), here)));
    }
    if (now) body += group(now.short, now.objects.map((o, i) => item(`/tinh-toan/${now.name}/${o.name}`, o.meaning, here === `/tinh-toan/${now.name}` && !i ? `/tinh-toan/${now.name}/${o.name}` : here)));
    else body += group(now ? "Gói khác" : "Các gói", index.compute.filter((p) => p.ready && p !== now).map((p) => item(`/tinh-toan/${p.name}/${p.objects[0].name}`, p.short, here)));
    body += group("Tất cả", [item("/tinh-toan", "Danh sách các gói", here), ...(figures ? [] : [item("/tinh-toan/theme-hinh", "Theme của hình", here)])]);
  }
  if (area === "kieu-sach") {
    const inside = here.startsWith("/kieu-sach/lenh-chung"), own = here.startsWith("/kieu-sach/lenh-rieng"), { topics } = index.own;
    body += group("Tra cứu", [item("/kieu-sach", `Tủ ${index.styles.length} kiểu sách`, here), item("/kieu-sach/lenh-chung", `${index.commands.length} lệnh dùng chung`, here), item("/kieu-sach/lenh-rieng", `${index.own.count} lệnh riêng`, here)]);
    if (own) for (const area of new Set(topics.map((t) => t.area))) body += group(area, topics.filter((t) => t.area === area).map((t) => item(`/kieu-sach/lenh-rieng/${t.id}`, t.title, here)));
    if (inside) for (const level of new Set(index.commands.map((x) => x.level))) body += group(level, index.commands.filter((x) => x.level === level).map((x) => item(`/kieu-sach/lenh-chung/${x.id}`, x.command, here)));
    else if (!own) body += group("Từng kiểu", index.styles.map((s) => item(`/kieu-sach/${s.id}`, `${String(s.number).padStart(2, "0")} ${s.meaning}`, here)));
  }
  if (area === "demo") body += group("Có kiểu sách", index.demos.filter((d) => !d.plain).map((d) => item(`/demo/${d.id}`, d.title, here))) + group("Chỉ dùng gói tính toán", index.demos.filter((d) => d.plain).map((d) => item(`/demo/${d.id}`, d.title, here)));
  if (area === "dev") {
    const posts = index.pages.filter((p) => p.area === area), [, tool, open] = here.split("/").slice(1);
    body = [...new Set(posts.map((p) => p.group))].map((g) => group(g, posts.filter((p) => p.group === g).map((p) => item(`/dev/${p.id}`, p.title, here)))).join("");
    body += group("Tra mã", [["ham", "Danh sách hàm"], ["khoa", "Bảng khóa"], ["hop-dong", "Hợp đồng Book*"], ["ma-nguon", "Mã nguồn kiểu sách"]].map(([id, label]) => item(`/dev/${id}`, label, open ? "" : here)));
    const module = index.modules.find((m) => tool === "ham" && m.id === open);
    if (module) body += group(module.package, index.modules.filter((m) => m.package === module.package).map((m) => item(`/dev/ham/${m.id}`, m.id.replace(`${m.package}-`, ""), here)));
  }
  return `<div class="areas">${areas(area)}</div>${body}`;
}
const areas = (area) => group("Các phần", AREAS.map(([id, label]) => `<li><a href="#/${id}"${id === area ? ' aria-current="page"' : ""}>${label}</a></li>`));

/* --- tổng quan --- */
function home() {
  const { compute, styles, status, plans, commands, build } = GUIDE.data.index;
  const objects = compute.reduce((n, p) => n + p.objects.length, 0);
  const number = (value, label) => `<div><dt>${value}</dt><dd>${label}</dd></div>`;
  const covers = ["university-01", "notebook-07", "school-10", "exam-04", "school-13", "exam-05", "school-12", "school-11"]
    .map((key) => styles.find((s) => s.id.startsWith(key))).filter(Boolean);
  const done = (list) => list.filter((x) => x.ready).length;
  return `<section class="hero"><h1>Viết một lần, tính tự động, in thành mười bốn kiểu sách</h1>
<p>Hai thư viện LaTeX: một bên giải toán và vẽ hình, một bên dàn trang sách.</p>
<div class="shelf">${covers.map((s) => `<a href="${href("kieu-sach", s.id)}" aria-label="${esc(s.meaning)}"><img src="img/cover/${s.id}-1.webp" alt=""></a>`).join("")}</div></section>
<dl class="nums">${number(`${compute.length} gói`, `tính toán, ${objects} loại bài toán`)}${number(`${styles.length} kiểu`, "sách, chung một bộ lệnh")}
${status?.atlas ? number(`${status.atlas.good}/${status.atlas.all}`, "hình đạt kiểm toán học") : number("Chưa có", "báo cáo kiểm hình")}
${status?.style ? number(`${status.style.pages} trang`, "đã so ảnh với bản chuẩn") : number("Chưa có", "báo cáo so ảnh")}</dl>
<div class="doors"><div><h2>Tôi muốn dùng</h2><p>Chọn bài toán, chép mã mẫu và xem kết quả thật ngay bên cạnh.</p><a href="#/tinh-toan/bat-dau">Bắt đầu từ ba bước</a></div>
<div><h2>Xem thành phẩm</h2><p>Chương sách, đề thi, phiếu học tập, báo cáo: có mã nguồn và từng trang.</p><a href="#/demo">Mở demo</a></div>
<div><h2>Tôi muốn sửa mã</h2><p>Một lệnh đi qua những tệp nào, sửa ở đâu, kiểm lại bằng gì.</p><a href="#/dev">Mở phần nhà phát triển</a></div></div>
<section class="band"><h2>Hai thư viện nối với nhau thế nào</h2>
<div class="map"><div><h3>TeX-Compute</h3><ul><li>Giải bài toán, cất kết quả theo tên</li><li>In số ở dạng phân số, căn hoặc thập phân</li><li>Vẽ hình theo vai trò, không gắn cứng màu</li></ul></div>
<div><h3>Tài liệu của bạn</h3><ul><li>Đề bài, lời giải, đáp án dùng chung một phép tính</li><li>Hình tự lấy bảng màu của kiểu sách</li></ul></div>
<div><h3>TeX-Style</h3><ul><li>${styles.length} kiểu sách dùng chung ${commands.length} lệnh Book*</li><li>Đổi kiểu bằng khóa style, đổi màu bằng khóa theme</li><li>Bản học sinh, giáo viên, đáp án từ một tệp</li></ul></div></div>
<p><a href="#/kieu-sach/ket-hop">Cách dùng gói tính toán trong sách</a></p></section>
<section class="band"><h2>Tình trạng kiểm định</h2>${statusTable(status)}</section>
<section class="band"><h2>Kế hoạch của dự án</h2><p>Trạng thái chép từ đầu mỗi tệp kế hoạch.</p><div class="scroll"><table><tr><th>Kế hoạch</th><th>Trạng thái ghi trong tệp</th></tr>
${plans.map((p) => `<tr><td><a href="${p.url}">${esc(p.title.replace(/`/g, ""))}</a></td><td>${esc(p.state)}</td></tr>`).join("")}</table></div>
<p>Riêng app này đang có ${done(compute)}/${compute.length} gói tính toán và đủ ${styles.length} kiểu sách.</p></section>`;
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
  return `<h1>Mười gói tính toán</h1><p class="lead">Mỗi gói lo một mảng toán và dùng cùng một cách viết lệnh. Màu và nét của hình nằm ở <a href="#/tinh-toan/theme-hinh">theme của hình</a>.</p><ul class="packs">
${GUIDE.data.index.compute.map((p) => `<li><div><h2>${esc(p.meaning)}</h2><p><code>${p.name}</code>, lệnh bắt đầu bằng <code>\\${p.prefix}</code></p></div>
<div>${p.objects.map((o) => `<p class="objs">${p.ready ? `<a href="${href("tinh-toan", p.name, o.name)}">${esc(o.meaning)}</a>` : esc(o.meaning)}</p>`).join("")}${p.ready ? "" : "<p>Trang hướng dẫn đang được viết.</p>"}</div></li>`).join("")}</ul>`;
}
function figure(name, x, theme = "page") {
  const image = x.images[theme];
  if (!image) return '<p class="none">Chưa có kết quả: bản này dựng không qua TeX.</p>';
  return `<img src="img/${name}/${image[0]}" width="${Math.round(image[1] * 1.45)}" height="${Math.round(image[2] * 1.45)}" alt="Kết quả: ${esc(x.title)}" loading="lazy">`;
}
function direct(code) {
  if (!code) return "";
  return `<div class="cap twin"><span>Cách 2: viết thẳng giá trị, thay cho lệnh cùng loại ở trên</span><button type="button" data-copy>Sao chép</button></div><pre class="twin">${tex(code)}</pre>`;
}
function example(name, x) {
  const themes = Object.keys(x.images).filter((t) => t !== "page");
  const labels = { bw: "đen trắng", default: "mặc định" };
  return `<section class="example" data-example="${name}/${x.key}"><h3>${esc(x.title)}</h3>${x.note ? `<p>${esc(x.note)}</p>` : ""}
<div class="pair"><div><div class="cap"><span>${x.direct ? "Cách 1: gọi theo tên" : "Mã bạn viết"}</span><button type="button" data-copy>Sao chép</button></div><pre>${tex(x.code)}</pre>${direct(x.direct)}</div>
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
<p>Lệnh: ${[thing.solve && "Solve", thing.draw && "Draw"].filter(Boolean).map((v) => `<code>\\${p}${v}${id}</code>`).join(", ")}. Nạp gói: <code>\\usepackage[draw]{${name}}</code></p>
<p>Nhờ AI viết mã: đưa cho nó <a href="huong-dan-ai/${name}.md" download>tệp hướng dẫn ${name}.md</a> kèm đề bài. Để biên dịch, tải <a href="tai-ve/tex-compute.zip" download>bộ tệp .sty</a>.</p>
${thing.examples.map((e) => example(name, e)).join("")}${scenes(name, thing.scenes)}
<h2>Bạn khai gì</h2><div class="scroll"><table><tr><th>Khóa</th><th>Ý nghĩa</th><th>Nhận</th><th>Ví dụ</th></tr>
${thing.keys.map((k) => `<tr><td class="key"><code>${k.key}</code>${k.need ? '<span class="need">bắt buộc</span>' : ""}</td><td>${first(k.about)}${k.idle ? '<span class="need">Thư viện nhận khóa này nhưng chưa dùng tới.</span>' : ""}</td><td class="opt">${values(k)}${k.default !== undefined && k.default !== null ? `; mặc định <code>${esc(k.default)}</code>` : ""}</td><td>${k.idle ? "" : `<code>${k.values && !k.values.includes(k.example) ? esc(k.values[0]) : esc(k.example)}</code>${k.direct ? ` hoặc <code>${esc(k.direct)}</code>` : ""}`}</td></tr>`).join("")}</table></div>
<h2>Bạn lấy được gì</h2><p>In bằng <code>\\${p}Print{from=${esc(x.ids[0])}.tên-trường}</code>. Cột cuối là giá trị của ví dụ “${esc(x.title)}”.</p>
<div class="scroll"><table class="fields"><tr><th>Trường</th><th>Ý nghĩa</th><th>Giá trị</th></tr>
${thing.fields.map((f) => `<tr><td class="key"><code>${f.name}</code></td><td>${first(f.about)}${f.fixed ? '<span class="need">Thư viện chưa tính trường này: giá trị luôn như vậy.</span>' : ""}</td><td>${spoken(x.values[f.name]) || '<span class="opt">trống</span>'}</td></tr>`).join("")}</table></div>
<p class="opt">Mã nguồn: ${thing.sources.map((s) => `<a class="src" href="${s.url}">${esc(s.label)}</a>`).join(", ")}</p>`;
}

/* --- theme của hình --- */
const themeTitle = (t) => t.kind === "book" ? `${two(t.number)} ${t.short}` : t.id === "@id@" ? "khuôn gói mới" : t.id;
const themeLink = (t) => `<a href="${href("tinh-toan", "theme-hinh", t.id)}">${t.kind === "book" ? esc(themeTitle(t)) : `<code>${esc(t.id)}</code>`}</a>`;
const swatches = (data, m) => `<span class="swatches">${data.colors.map((c) => `<i style="background:#${m[c]}" title="${data.names[c]}: #${m[c]}"></i>`).join("")}</span>`;
const themeImage = (row, label, lazy = true) => row ? `<img src="img/theme/${row[0]}" srcset="img/theme/${row[0].replace(".webp", "-nho.webp")} ${Math.round(row[1] / 2)}w, img/theme/${row[0]} ${row[1]}w" sizes="300px" width="${Math.round(row[1] * 0.56)}" height="${Math.round(row[2] * 0.56)}" alt="${esc(label)}"${lazy ? ' loading="lazy"' : ""}>` : '<p class="none">Chưa có kết quả: bản này dựng không qua TeX.</p>';
const figurePick = (data) => `<div class="picks"><label><span>Hình mẫu</span><select data-figure>${data.figures.map((f) => `<option value="${f.id}">${esc(f.title)}</option>`).join("")}</select></label></div>`;
function themeCard(data, t, look) {
  const label = t.kind === "book" ? look?.name || "bản mặc định" : t.id, images = look?.images || {};
  return `<figure data-hue="${look?.hue || ""}"><a href="${href("tinh-toan", "theme-hinh", t.id)}" aria-hidden="true" tabindex="-1"><div class="out" data-images="${esc(JSON.stringify(images))}" data-label="${esc(`${themeTitle(t)}, ${label}`)}"${look ? ` style="background:#${look.measure.canvas}"` : ""}>${themeImage(images[data.figures[0].id], `${themeTitle(t)}, ${label}`)}</div></a><figcaption><b>${esc(label)}</b>${look ? swatches(data, look.measure) : ""}</figcaption></figure>`;
}
function themesOfBooks(data) {
  const books = data.themes.filter((t) => t.kind === "book"), looks = books.flatMap((t) => t.looks), hues = [...new Set(looks.map((x) => x.hue))];
  return `<h1>Theme của hình</h1><p class="lead">Gói tính toán chỉ nói vẽ trục, vẽ đường cong. Theme quyết định trục và đường cong màu gì, dày bao nhiêu. Mỗi kiểu sách có một theme riêng, tự chọn theo khóa <code>style</code>.</p>
${figurePick(data)}${looks.length ? `<div class="picks" data-hues><span>Màu chính</span>${["", ...hues].map((h, i) => `<button type="button" data-hue="${h}" aria-pressed="${!i}">${h ? `${first(h)} (${looks.filter((x) => x.hue === h).length})` : `Tất cả (${looks.length})`}</button>`).join("")}</div>` : ""}
${books.map((t) => `<section class="theme-row"><h2>${themeLink(t)}</h2><p>${esc(t.about)} <span class="opt">Đổi màu: ${data.sources[t.source]}.</span></p><div class="scenes themes">${(t.looks.length ? t.looks : [null]).map((x) => themeCard(data, t, x)).join("")}</div></section>`).join("")}`;
}
function themesShared(data) {
  return `<h1>Theme ngoài sách</h1><p class="lead">Dùng khi viết tài liệu thường, hoặc muốn một hình khác với kiểu sách. Chọn bằng <code>\\TCTheme{name=...}</code>.</p>${figurePick(data)}
${data.groups.map((g) => { const list = data.themes.filter((t) => t.group === g.id); return `<section class="theme-row"><h2>${esc(g.title)}</h2><p>${esc(g.about)}</p>${list.some((t) => !t.still) ? `<div class="scenes themes">${list.filter((t) => !t.still).map((t) => themeCard(data, t, t.looks[0])).join("")}</div>` : ""}<ul>${list.map((t) => `<li>${themeLink(t)}: ${esc(t.about)}</li>`).join("")}</ul></section>`; }).join("")}`;
}
function themesSync(data) {
  const books = data.themes.filter((t) => t.kind === "book"), rows = [...books, ...data.themes.filter((t) => t.kind === "shared" && Object.keys(t.tokens).length > 1 && !["kiem-thu", "khuon"].includes(t.group))];
  const name = (id) => themeLink(data.themes.find((t) => t.id === id)), by = (key, label) => [...new Set(books.map((t) => t[key]))].map((v) => `<tr><td>${first(label(v))}</td><td>${books.filter((t) => t[key] === v).map(themeLink).join(", ")}</td></tr>`).join("");
  return `<h1>Bảng đồng bộ</h1><p class="lead">Theme nào tự khai phần nào, và chỗ nào các sách còn lệch nhau.</p>
<h2>Theme khai những gì</h2><p>Mỗi ô là số vai trò theme tự khai trong nhóm. Ô trống là dùng nét của theme gốc <code>default</code>.</p>
<div class="matrix" tabindex="0" role="region" aria-label="Bảng đồng bộ theme"><table><thead><tr><th scope="col">Theme</th><th scope="col"><a><span>Màu</span></a></th>${data.families.map((f) => `<th scope="col"><a title="${f.roles} vai trò; gói dùng: ${f.users.join(", ") || "lõi"}"><span>${esc(f.title)}</span></a></th>`).join("")}</tr></thead>
<tbody>${rows.map((t) => `<tr data-spread><th scope="row">${themeLink(t)}</th><td>${data.colors.filter((c) => t.tokens[`color.${c}`]).length}/${data.colors.length}</td>${t.families.map((n) => `<td>${n ? `<span class="count">${n}</span>` : ""}</td>`).join("")}</tr>`).join("")}</tbody></table></div>
<h2>Xếp theo cách đổi màu</h2><table><tr><th>Cách đổi</th><th>Kiểu sách</th></tr>${by("source", (v) => data.sources[v])}</table>
<h2>Xếp theo mức can thiệp vào nét</h2><table><tr><th>Mức</th><th>Kiểu sách</th></tr>${by("depth", (v) => v)}</table>
<h2>Chỗ chưa đồng bộ</h2><p>Máy soát từ số đo của hình. Chưa sửa gì: đổi màu hay nét là đổi hình thức, phải duyệt ảnh trước.</p>
${data.gaps.map((g) => `<h3>${esc(g.title)} (${g.rows.length})</h3><p>${esc(g.why)}</p><p>${g.rows.map(([id, more]) => name(id) + (more ? `: ${esc(more)}` : "")).join("; ")}</p>`).join("")}
<h2>Nét và chữ</h2><p>Chữ là phông khai ở <code>font.label</code>; số, công thức và tên đỉnh thường lấy phông toán hay phông chữ của trang nên có thể khác, như ở 01 Stewart.</p><div class="scroll"><table class="tally"><tr><th>Theme</th><th>Mảnh</th><th>Thường</th><th>Đậm</th><th>Chấm điểm</th><th>Bề rộng</th><th>Chữ</th><th>Đầu trục</th></tr>${rows.filter((t) => t.looks.length).map((t) => { const m = t.looks[0].measure; return `<tr><td>${themeLink(t)}</td>${["line.thin", "line.normal", "line.thick", "mark.radius"].map((k) => `<td>${m[k]} pt</td>`).join("")}<td>${(m["layout.figure"] / 28.4528).toFixed(1)} cm</td><td>${m.size} pt, ${esc(m.font)}</td><td>${esc(t.arrow)}</td></tr>`; }).join("")}</table></div>`;
}
function themesEdit(data) {
  const code = (text) => `<pre>${tex(text)}</pre>`;
  return `<h1>Sửa và thêm theme</h1><div class="body"><p class="lead">Theme chỉ khai phần khác với theme gốc.</p>
<h2>Sửa theme của một sách</h2><p>Sửa tệp <code>tctheme-&lt;style&gt;.code.tex</code> trong <code>src/def/</code> của gói. Màu trỏ tới tên màu của sách, không chép mã màu; nhờ vậy đổi <code>theme</code> hay sang chương thì hình tự đổi.</p>
${code("\\TCDefineTheme{\n  name = university-01-stewart, parent = default,\n  tokens = { color.primary = {named}{stCrimson}, line.thick = 1.2pt },\n  roles  = { table.arrow = {draw=stCrimson, line width=1pt} }\n}")}
<h2>Đổi riêng trong một tài liệu</h2>${code("\\TCTheme{name=sgk-vietnam}              % chọn theme khác\n\\TCTheme{mode=bw}                       % in đen trắng\n\\TCStyle{role=curve, style={dashed}}    % đổi một vai trò")}
<h2>Thêm theme dùng chung</h2><ol><li>Tạo <code>tctheme-&lt;tên&gt;.dtx</code> trong <code>TeX-Compute Library/core/src/</code>.</li><li>Ghi tên vào <code>themes</code> của <code>core/package.toml</code> và vào <code>tccore.dtx</code>.</li><li>Thêm một mục <code>[[shared]]</code> trong <code>TeX-Guide App/content/themes.toml</code>; quên thì CI báo lỗi.</li></ol>
<h2>Sau khi sửa</h2><ol><li>Chạy <code>python "TeX-Guide App/tools/theme_page.py"</code> rồi đẩy nhánh.</li><li>CI dựng lại hình; số đo đổi thì CI báo.</li><li>Chạy lại lệnh trên với <code>--take &lt;nhánh&gt;</code> để chép hình mới, xem ảnh rồi đẩy lần nữa.</li></ol>
<p>Cách ghép token và vai trò: <a href="#/dev/mau-va-theme">Màu, vai trò và theme</a>.</p></div>
<h2>Các token</h2><div class="scroll"><table><tr><th>Token</th><th>Dùng cho</th></tr>${Object.entries(data.tokens).map(([k, v]) => `<tr><td class="key"><code>${k}</code></td><td>${first(v)}</td></tr>`).join("")}</table></div>
<h2>Các nhóm vai trò</h2><div class="scroll"><table><tr><th>Nhóm</th><th>Số vai trò</th><th>Gói dùng</th></tr>${data.families.map((f) => `<tr><td>${esc(f.title)}</td><td>${f.roles}</td><td>${f.users.map((u) => `<code>${u}</code>`).join(", ") || "lớp vẽ của lõi"}</td></tr>`).join("")}</table></div>`;
}
function themePage(data, t, variant) {
  const now = t.looks.find((x) => x.id === variant) || t.looks[0], book = t.kind === "book", at = (v) => `/tinh-toan/theme-hinh/${t.id}/${v}`;
  const chapter = now?.id.startsWith("chuong-"), option = now && t.variants.indexOf(now.id) > 0 ? `,theme=${now.id}` : "";
  const use = book ? `\\documentclass[style=${t.id}${option}]{tsbook}\n\\usepackage[draw]{fastfunc}   % hình tự theo theme này` : t.mode ? "\\TCTheme{mode=bw}" : `\\TCTheme{name=${t.id}}`;
  const own = Object.entries(t.roles), named = (v) => /^\{named\}\{(.+)\}$/.exec(v || "")?.[1];
  return `<h1>${book ? esc(themeTitle(t)) : `<code>${esc(t.id)}</code>`}</h1><p class="lead">${esc(t.about)}</p>
${["kiem-thu", "khuon"].includes(t.group) ? "" : `<div class="cap use"><span>Cách chọn</span><button type="button" data-copy>Sao chép</button></div><pre>${tex(use)}</pre>`}
${t.looks.length > 1 ? `<div class="picks"><span>Bản màu</span>${t.looks.map((x) => `<button type="button" data-go="${at(x.id)}" aria-pressed="${x === now}">${esc(x.name)}</button>`).join("")}</div>` : ""}
${now ? `<h2>Hình mẫu${t.looks.length > 1 ? `: ${esc(now.name)}` : ""}</h2>${chapter ? "<p>Chỉ đồ thị được dựng ở từng chương; các hình khác đổi màu chính theo cùng cách.</p>" : ""}<div class="scenes themes big">${data.figures.filter((f) => now.images[f.id]).map((f) => `<figure><div class="out" style="background:#${now.measure.canvas}">${themeImage(now.images[f.id], f.title)}</div><figcaption><b>${esc(f.title)}</b><small>${esc(f.about)}</small></figcaption></figure>`).join("")}</div>` : t.still ? "" : '<p class="none">Chưa có kết quả: bản này dựng không qua TeX.</p>'}
${now ? `<h2>Màu</h2><div class="scroll"><table><tr><th>Token</th><th>Dùng cho</th><th>${book ? "Tên màu trong gói" : "Khai là"}</th>${t.looks.map((x) => `<th>${esc(x.name)}</th>`).join("")}</tr>${data.colors.map((c) => { const raw = t.tokens[`color.${c}`]; return `<tr><td class="key"><code>color.${c}</code></td><td>${first(data.tokens[`color.${c}`])}</td><td>${raw ? `<code>${esc(named(raw) || raw)}</code>` : '<span class="opt">của theme gốc</span>'}</td>${t.looks.map((x) => `<td class="hex"><i style="background:#${x.measure[c]}"></i><code>${x.measure[c]}</code></td>`).join("")}</tr>`; }).join("")}</table></div>
<h2>Nét, chữ, kích thước</h2><p>Nét mảnh ${now.measure["line.thin"]} pt, nét thường ${now.measure["line.normal"]} pt, nét đậm ${now.measure["line.thick"]} pt. Chấm điểm bán kính ${now.measure["mark.radius"]} pt. Chữ khai ở <code>font.label</code>: ${now.measure.size} pt, ${esc(now.measure.font)}. Hình rộng nhất ${(now.measure["layout.figure"] / 28.4528).toFixed(1)} cm.</p>` : ""}
<h2>Vai trò tự khai</h2>${own.length ? `<p>${own.length} vai trò; phần còn lại dùng nét của theme ${esc(t.parent || "gốc")}.</p><div class="scroll"><table>${own.map(([k, v]) => `<tr><td class="key"><code>${esc(k)}</code></td><td><code>${esc(v)}</code></td></tr>`).join("")}</table></div>` : "<p>Không khai vai trò nào: chỉ đổi token.</p>"}
<p class="opt">Mã nguồn: <a class="src" href="${t.url}">${esc(t.path.split("/").pop())}</a>${book ? `. Xem cả cuốn: <a href="${href("kieu-sach", t.id)}">trang của kiểu sách</a>` : ""}</p>`;
}
async function themePages(id = "", variant = "") {
  const data = await load("themes"), t = data.themes.find((x) => x.id === id);
  const pages = { "": themesOfBooks, "dung-chung": themesShared, "dong-bo": themesSync, "sua-theme": themesEdit };
  return pages[id] ? pages[id](data) : t ? themePage(data, t, variant) : missing();
}

/* --- kiểu sách --- */
function styleList() {
  const { styles, commands } = GUIDE.data.index, kinds = [...new Set(styles.map((s) => s.group))];
  return `<h1>Mười bốn kiểu sách</h1><p class="lead">Cùng một văn bản, đổi khóa <code>style</code> là đổi cả cuốn. Mọi kiểu dùng chung <a href="#/kieu-sach/lenh-chung">${commands.length} lệnh Book*</a>.</p>
<div class="picks" data-filter><span>Loại sách</span>${["Tất cả", ...kinds].map((k, i) => `<button type="button" data-kind="${i ? k : ""}" aria-pressed="${!i}">${k}</button>`).join("")}</div><div class="covers">
${styles.map((s) => `<figure data-kind="${s.group}"><a href="${href("kieu-sach", s.id)}"><img src="img/cover/${s.id}-1.webp" alt="" loading="lazy"><b>${esc(s.meaning)}</b><small>${esc(s.group)}, ${s.themes.length > 1 ? `${s.themes.length} bảng màu` : "một bảng màu"}</small></a></figure>`).join("")}</div>`;
}
const shot = (folder, file, label, big) => `<figure><button type="button" data-zoom="img/${folder}/${file}" aria-label="Phóng to: ${esc(label)}"><img src="img/${folder}/${file}" alt="${esc(label)}"${big ? "" : ' loading="lazy"'}></button><figcaption>${esc(label)}</figcaption></figure>`;
/* Lệnh riêng: trang tổng hợp có hình nhỏ, rồi mỗi lệnh một trang. */
const ownImage = (x, lazy) => x.image ? `<img src="img/own/${x.image[0]}" width="${Math.round(x.image[1] * 0.8)}" height="${Math.round(x.image[2] * 0.8)}" alt="Kết quả: ${esc(x.title)}"${lazy ? ' loading="lazy"' : ""}>` : x.still ? `<p class="still">${esc(x.still)}</p>` : '<p class="none">Chưa có kết quả: bản này dựng không qua TeX.</p>';
function ownList(s) {
  const count = s.own.reduce((n, x) => n + x.names.length, 0);
  return `<p>${count} lệnh và môi trường chỉ kiểu này có, dùng xen với <a href="#/kieu-sach/lenh-chung">lệnh dùng chung</a>; <a href="#/kieu-sach/lenh-rieng">so với các kiểu khác</a>. Bấm vào tên để xem mã, tham số và mọi hình.</p>
${[...new Set(s.own.map((x) => x.group))].map((g) => `<h2>${esc(g)}</h2><div class="looks own">${s.own.filter((x) => x.group === g).map((x) => `<figure><a href="${href("kieu-sach", s.id, "lenh-rieng", x.id)}" aria-hidden="true" tabindex="-1"><div class="out">${ownImage(x.examples[0], true)}</div></a><figcaption><a href="${href("kieu-sach", s.id, "lenh-rieng", x.id)}"><code>${x.id}</code></a> ${esc(x.names[0].about)}${x.names.length > 1 ? `<small>Dùng bên trong: ${x.names.slice(1).map((n) => `<code>${n.name}</code>`).join(", ")}</small>` : ""}</figcaption></figure>`).join("")}</div>`).join("")}
<details><summary>Bảng tra gọn, màu và lỗi thường gặp</summary><div class="body">${s.api}</div></details>`;
}
function ownPage(s, x) {
  const near = s.own.filter((y) => y.group === x.group && y !== x);
  const about = (n) => `${n.args.length ? `<div class="scroll"><table><tr><th>Đối số</th><th>Ý nghĩa</th></tr>${n.args.map((a) => `<tr><td class="key"><code>${esc(a.arg)}</code></td><td>${first(a.about)}</td></tr>`).join("")}</table></div>` : "<p>Không có đối số.</p>"}
${n.keys.length ? `<div class="scroll"><table><tr><th>Khóa</th><th>Ý nghĩa</th><th>Nhận</th></tr>${n.keys.map((k) => `<tr><td class="key"><code>${k.key}</code></td><td>${first(k.about)}</td><td class="opt">${k.values.length ? k.values.map((v) => `<code>${esc(v)}</code>`).join(", ") : esc(k.kind)}; mặc định <code>${esc(k.default)}</code></td></tr>`).join("")}</table></div>` : ""}`;
  return `<h2><code>${x.id}</code></h2><p>${esc(x.names[0].about)}</p>
${x.examples.map((e) => `<section class="example"><h3>${esc(e.title)}</h3>${e.note ? `<p>${esc(e.note)}</p>` : ""}<div class="pair"><div><div class="cap"><span>Mã bạn viết</span><button type="button" data-copy>Sao chép</button></div><pre>${tex(e.code)}</pre></div><div><div class="cap"><span>Kết quả, bản giáo viên</span></div><div class="out">${ownImage(e)}</div></div></div></section>`).join("")}
<h2>Bạn khai gì</h2>${x.names.map((n) => `<h3><code>${esc(n.sign)}</code></h3>${n === x.names[0] ? "" : `<p>${esc(n.about)}</p>`}${about(n)}`).join("")}
${near.length ? `<h2>Cùng nhóm: ${esc(x.group.toLowerCase())}</h2><p>${near.map((y) => `<a href="${href("kieu-sach", s.id, "lenh-rieng", y.id)}"><code>${y.id}</code></a>`).join(", ")}</p>` : ""}<p><a href="${href("kieu-sach", s.id, "lenh-rieng")}">Tất cả lệnh riêng của kiểu này</a></p>`;
}
async function stylePage(id, tab = "trang-mau", name = "") {
  const s = await load(`style-${id}`), demo = await load(`demo-${GUIDE.data.index.demos[0].id}`), pages = demo.pages[id] || {};
  const extra = s.themes.slice(1), tabs = [["trang-mau", "Trang mẫu"], ...(extra.length ? [["bang-mau", "So bảng màu"]] : []), ["hai-ban", "Học sinh và giáo viên"], ["tuy-chon", "Tùy chọn"], ...(s.usage ? [["cach-dung", "Cách dùng"]] : []), ["lenh-rieng", "Lệnh riêng"]];
  const folder = `demo-${demo.id}/${id}`, none = '<p class="none">Chưa có kết quả: bản này dựng không qua TeX.</p>';
  const views = {
    "trang-mau": () => `<p>Bản mẫu dùng đủ các thành phần của kiểu này. Bấm vào trang để phóng to.</p><div class="pages">${s.showcase.map((f, i) => shot(id, f, `Trang ${i + 1}`)).join("")}</div>`,
    "bang-mau": () => !pages.student ? none : `<p>Cùng một chương, chỉ đổi khóa <code>theme</code>. Đồ thị do gói tính toán vẽ và đổi màu theo; xem <a href="${href("tinh-toan", "theme-hinh", id)}">theme hình của kiểu này</a>.</p>${range(pages.student.length).slice(0, 2).map((i) => `<h3>Trang ${i + 1}</h3><div class="pages">${[["student", `${s.themes[0]} (mặc định)`], ...extra.map((t) => [t, t])].map(([v, label]) => pages[v]?.[i] ? shot(folder, pages[v][i], label) : "").join("")}</div>`).join("")}`,
    "hai-ban": () => !pages.student ? none : `<p>Một tệp nguồn, đổi khóa <code>mode</code>.</p>${range(Math.max(pages.student.length, pages.teacher.length)).map((i) => `<div class="pages two">${["student", "teacher"].map((v) => pages[v][i] ? shot(folder, pages[v][i], `${v === "student" ? "Học sinh" : "Giáo viên"}, trang ${i + 1}`) : "<figure></figure>").join("")}</div>`).join("")}`,
    "tuy-chon": () => `<p>Viết trong <code>\\documentclass[style=${id},...]{tsbook}</code>. Giá trị đầu là mặc định.</p><div class="scroll"><table><tr><th>Tùy chọn</th><th>Ý nghĩa</th><th>Kiểu này nhận</th></tr>${s.options.map((o) => `<tr><td class="key"><code>${o.key}</code></td><td>${first(o.about)}</td><td class="opt">${o.values.map((v) => `<code>${esc(v)}</code>`).join(", ")}</td></tr>`).join("")}</table></div>`,
    "cach-dung": () => `<div class="body">${s.usage}</div>`,
    "lenh-rieng": () => !s.own ? `<div class="body">${s.api}</div>` : name ? ownPage(s, s.own.find((x) => x.id === name)) : ownList(s),
  };
  if (tab === "lenh-rieng" && name && !s.own?.some((x) => x.id === name)) return missing();
  const now = views[tab] ? tab : "trang-mau";
  return `<h1>${esc(s.meaning)}</h1><p class="lead"><code>style=${id}</code>, biên dịch bằng LuaLaTeX. Bảng màu: ${s.themes.map(esc).join(", ")}.</p>
<p>Nhờ AI soạn: đưa cho nó <a href="huong-dan-ai/${id}.md" download>tệp hướng dẫn ${id}.md</a> kèm nội dung. Để biên dịch, tải <a href="tai-ve/${id}.zip" download>bộ tệp của kiểu sách</a>.</p>
<nav class="tabs" aria-label="Nội dung">${tabs.map(([k, label]) => `<a href="${href("kieu-sach", id, k)}"${k === now ? ' aria-current="page"' : ""}>${label}</a>`).join("")}</nav>${views[now]()}`;
}

const bookImage = (x, s, lazy) => x.images[s.id] ? `<img src="img/book/${x.images[s.id][0]}" width="${Math.round(x.images[s.id][1] * 0.8)}" height="${Math.round(x.images[s.id][2] * 0.8)}" alt="${esc(x.title)} ở kiểu ${esc(s.meaning)}"${lazy ? ' loading="lazy"' : ""}>` : '<p class="none">Chưa có kết quả: bản này dựng không qua TeX.</p>';
function commandList() {
  const { commands } = GUIDE.data.index;
  return `<h1>${commands.length} lệnh dùng chung</h1><p class="lead">Viết sách bằng các lệnh này thì đổi sang kiểu nào cũng chạy. Số thứ tự và tham chiếu giữ nguyên.</p>
${[...new Set(commands.map((x) => x.level))].map((level) => `<h2>${level}</h2><div class="scroll"><table>${commands.filter((x) => x.level === level).map((x) => `<tr><td class="key"><a href="${href("kieu-sach", "lenh-chung", x.id)}"><code>${x.command}</code></a></td><td>${first(x.about)}</td></tr>`).join("")}</table></div>`).join("")}`;
}
async function commandPage(id) {
  const x = (await load("book")).find((c) => c.id === id), { styles } = GUIDE.data.index;
  if (!x) return missing();
  const kind = (k) => k.values ? k.values.map((v) => `<code>${esc(v)}</code>`).join(", ") : k.kind === "true, false" ? "<code>true</code>, <code>false</code>" : esc(k.kind);
  return `<h1>${x.command}</h1><p class="lead">${esc(x.intro)}</p><p>${x.environment ? "Môi trường" : "Lệnh"} thuộc nhóm ${x.level.toLowerCase()}, chạy ở cả ${styles.length} kiểu sách.</p>
${x.examples.map((e) => `<section class="example" data-book="${e.key}"><h3>${esc(e.title)}</h3>${e.note ? `<p>${esc(e.note)}</p>` : ""}<div class="pair"><div><div class="cap"><span>Mã bạn viết</span><button type="button" data-copy>Sao chép</button></div><pre>${tex(e.code)}</pre></div>
<div><div class="cap"><label>Kiểu sách <select data-style>${styles.map((s) => `<option value="${s.id}">${esc(s.meaning)}</option>`).join("")}</select></label></div><div class="out">${bookImage(e, styles[0])}</div></div></div>
<details class="all"><summary>Xem ở cả ${styles.length} kiểu sách</summary><div class="looks">${styles.map((s) => `<figure><div class="out">${bookImage(e, s, true)}</div><figcaption><a href="${href("kieu-sach", s.id)}">${esc(s.meaning)}</a></figcaption></figure>`).join("")}</div></details></section>`).join("")}
${x.keys.length ? `<h2>Bạn khai gì</h2><div class="scroll"><table><tr><th>Khóa</th><th>Ý nghĩa</th><th>Nhận</th></tr>${x.keys.map((k) => `<tr><td class="key"><code>${k.key}</code></td><td>${first(k.about || KEY_NAMES[k.key] || "")}</td><td class="opt">${kind(k)}${k.default ? `; mặc định <code>${esc(k.default)}</code>` : ""}${k.idle.length ? `<details><summary>${k.idle.length} kiểu không dùng khóa này</summary>${k.idle.map((s) => esc(styles.find((x) => x.id === s).meaning)).join("; ")}</details>` : ""}</td></tr>`).join("")}</table></div>` : "<p>Lệnh này không có khóa.</p>"}`;
}
/* Đối chiếu lệnh riêng của mọi kiểu: bảng theo nhu cầu, rồi mỗi nhu cầu một trang đặt hình cạnh nhau. */
const two = (n) => String(n).padStart(2, "0");
const ownLink = (style, x) => `<a href="${href("kieu-sach", style, "lenh-rieng", x.item)}"><code>${x.name}</code></a>`;
async function comparePage() {
  const { styles, topics } = await load("compare"), kinds = [...new Set(styles.map((s) => s.group))], { commands } = GUIDE.data.index;
  const sum = (key) => styles.reduce((n, s) => n + s[key], 0), spread = (t) => Object.keys(t.cells).length;
  const buttons = (name, rows) => rows.map(([value, label], i) => `<button type="button" data-${name}="${value}" aria-pressed="${!i}">${label}</button>`).join("");
  const many = topics.filter((t) => spread(t) >= 3), ideas = many.filter((t) => !t.book.length).sort((a, b) => spread(b) - spread(a));
  return `<h1>So lệnh riêng của ${styles.length} kiểu sách</h1><p class="lead">${sum("commands") + sum("environments")} lệnh và môi trường ngoài <a href="#/kieu-sach/lenh-chung">${commands.length} lệnh dùng chung</a>, xếp theo ${topics.length} nhu cầu. Bấm vào tên nhu cầu để xem hình của các kiểu cạnh nhau.</p>
<div class="picks" data-matrix><span>Kiểu sách</span>${buttons("kind", [["", "Tất cả"], ...kinds.map((k) => [k, k])])}</div>
<div class="picks" data-matrix><span>Nhu cầu</span>${buttons("spread", [["", "Tất cả"], ["3", `Từ ba kiểu (${many.length})`], ["2", `Hai kiểu (${topics.filter((t) => spread(t) === 2).length})`], ["1", `Một kiểu (${topics.filter((t) => spread(t) === 1).length})`]])}</div>
<div class="picks" data-matrix><span>Trong ô</span>${buttons("cell", [["count", "Số lệnh"], ["names", "Tên lệnh"]])}</div>
<div class="matrix" tabindex="0" role="region" aria-label="Bảng đối chiếu lệnh riêng"><table><thead><tr><th scope="col">Nhu cầu</th>${styles.map((s) => `<th scope="col" data-kind="${s.group}"><a href="${href("kieu-sach", s.id, "lenh-rieng")}"><b>${two(s.number)}</b><span>${esc(s.short)}</span></a></th>`).join("")}<th scope="col" class="sum">Số kiểu</th></tr></thead>
${[...new Set(topics.map((t) => t.area))].map((area) => `<tbody><tr class="area"><th colspan="${styles.length + 2}" scope="rowgroup"><span>${esc(area)}</span></th></tr>${topics.filter((t) => t.area === area).map((t) => `<tr data-spread="${Math.min(spread(t), 3)}"><th scope="row"><a href="${href("kieu-sach", "lenh-rieng", t.id)}">${esc(t.title)}</a></th>${styles.map((s) => {
    const list = t.cells[s.id] || [], all = list.reduce((n, x) => n + 1 + x.more.length, 0);
    return `<td data-kind="${s.group}">${all ? `<a class="count" href="${href("kieu-sach", "lenh-rieng", t.id)}" title="${list.map((x) => x.name).join(", ")}" aria-label="${esc(s.short)}: ${all} lệnh">${all}</a><span class="names">${list.map((x) => ownLink(s.id, x) + (x.more.length ? ` <small>+${x.more.length}</small>` : "")).join("<br>")}</span>` : ""}</td>`;
  }).join("")}<td class="sum">${spread(t)}</td></tr>`).join("")}</tbody>`).join("")}</table></div>
<p class="opt">Ô trống: kiểu đó chưa có lệnh riêng cho nhu cầu này. Ở chế độ tên lệnh, +2 nghĩa là có thêm hai lệnh con dùng bên trong.</p>
<h2>Có thể thành lệnh dùng chung</h2><p>${ideas.length} nhu cầu có ở từ ba kiểu sách trở lên mà chưa có lệnh <code>Book*</code> gần nghĩa. Cùng nhu cầu chưa chắc cùng cách viết: mở từng trang để so đối số và hình.</p>
<div class="scroll"><table><tr><th>Nhu cầu</th><th>Số kiểu</th><th>Lệnh</th></tr>${ideas.map((t) => `<tr><td><a href="${href("kieu-sach", "lenh-rieng", t.id)}">${esc(t.title)}</a></td><td>${spread(t)}</td><td class="opt">${styles.filter((s) => t.cells[s.id]).map((s) => ownLink(s.id, t.cells[s.id][0])).join(", ")}</td></tr>`).join("")}</table></div>
<h2>Từng kiểu sách</h2><p>“Nhu cầu riêng” là nhu cầu chỉ kiểu đó đáp ứng. “Tự vẽ” là số lệnh dùng chung có cách vẽ của gói, còn lại dùng bản dự phòng.</p>
<div class="scroll"><table class="tally"><tr><th>Kiểu sách</th><th>Lệnh</th><th>Môi trường</th><th>Khóa</th><th>Nhu cầu</th><th>Nhu cầu riêng</th><th>Bảng màu</th><th>Tự vẽ</th></tr>${styles.map((s) => `<tr><td><a href="${href("kieu-sach", s.id, "lenh-rieng")}">${two(s.number)} ${esc(s.short)}</a>${s.listed ? "" : '<span class="need">Chưa khai lệnh riêng</span>'}</td>${["commands", "environments", "keys", "topics", "alone", "themes"].map((k) => `<td>${s[k]}</td>`).join("")}<td>${s.native}/${commands.length}</td></tr>`).join("")}
<tr><th>Cộng</th>${["commands", "environments", "keys"].map((k) => `<th>${sum(k)}</th>`).join("")}<th>${topics.length}</th><th>${sum("alone")}</th><th></th><th></th></tr></table></div>`;
}
const bookLinks = (t) => t.book.map((id) => GUIDE.data.index.commands.find((c) => c.id === id)).map((c) => `<a href="${href("kieu-sach", "lenh-chung", c.id)}"><code>${c.command}</code></a>`).join(", ");
async function topicPage(id) {
  const { styles, topics } = await load("compare"), t = topics.find((x) => x.id === id);
  if (!t) return missing();
  const have = styles.filter((s) => t.cells[s.id]), lack = styles.filter((s) => !t.cells[s.id]), near = topics.filter((x) => x.area === t.area && x !== t);
  const pages = Object.fromEntries(await Promise.all(have.map(async (s) => [s.id, await load(`style-${s.id}`)])));
  const look = (s, x) => pages[s.id].own.find((y) => y.id === x.item);
  const uses = (x, code) => new RegExp(`\\\\(?:begin\\{)?${x.name}(?![A-Za-z])`).test(code);
  return `<h1>${esc(t.title)}</h1><p class="lead">${have.length}/${styles.length} kiểu sách có lệnh riêng cho nhu cầu này.${t.book.length ? ` Lệnh dùng chung gần nhất: ${bookLinks(t)}.` : " Chưa có lệnh dùng chung."}</p>
<div class="scroll"><table><tr><th>Kiểu sách</th><th>Cách viết</th><th>Việc</th></tr>${have.map((s) => t.cells[s.id].map((x, i) => `<tr><td>${i ? "" : `<a href="${href("kieu-sach", s.id, "lenh-rieng")}">${two(s.number)} ${esc(s.short)}</a>`}</td><td><a href="${href("kieu-sach", s.id, "lenh-rieng", x.item)}"><code>${esc(x.sign)}</code></a></td><td>${esc(x.about)}${x.more.length ? `<span class="need">Dùng bên trong: ${x.more.map((m) => `<code title="${esc(m.about)}">${m.name}</code>`).join(", ")}</span>` : ""}</td></tr>`).join("")).join("")}</table></div>
<h2>Hình cạnh nhau</h2><div class="looks own">${have.map((s) => t.cells[s.id].map((x) => { const examples = look(s, x).examples, e = examples.find((y) => uses(x, y.code)) || examples[0]; return `<figure><a href="${href("kieu-sach", s.id, "lenh-rieng", x.item)}" aria-hidden="true" tabindex="-1"><div class="out">${ownImage(e, true)}</div></a><figcaption><b>${two(s.number)} ${esc(s.short)}</b><br>${ownLink(s.id, x)} ${esc(x.about)}</figcaption></figure>`; }).join("")).join("")}</div>
${lack.length ? `<h2>Chưa có lệnh riêng</h2><p>${lack.map((s) => `<a href="${href("kieu-sach", s.id)}">${two(s.number)} ${esc(s.short)}</a>`).join(", ")}</p>` : ""}
<h2>Cùng nhóm: ${esc(t.area.toLowerCase())}</h2><p>${near.map((x) => `<a href="${href("kieu-sach", "lenh-rieng", x.id)}">${esc(x.title)}</a>`).join("; ")}</p><p><a href="#/kieu-sach/lenh-rieng">Về bảng đối chiếu</a></p>`;
}
/* Khóa có nghĩa hiển nhiên nên hợp đồng không ghi chú. */
const KEY_NAMES = { title: "tên hiện ở đầu", subtitle: "tên phụ", author: "tác giả", publisher: "nơi phát hành", year: "năm", number: "số thứ tự; none là không đánh số", label: "nhãn để gọi lại bằng BookRef", short: "tên ngắn cho đầu trang và mục lục", kind: "loại", form: "cách viết tham chiếu", caption: "chú thích của hình", place: "chỗ đặt hình", type: "loại câu hỏi", correct: "đánh dấu đáp án đúng" };

/* --- demo --- */
function demoList() {
  return `<h1>Demo</h1><p class="lead">Tài liệu hoàn chỉnh, có mã nguồn để chép.</p><ul class="packs">${GUIDE.data.index.demos.map((d) =>
    `<li><div><h2><a href="${href("demo", d.id)}">${esc(d.title)}</a></h2><p>${d.uses.map((u) => `<code>${esc(u)}</code>`).join(", ")}</p></div><p>${esc(d.about)}</p></li>`).join("")}</ul>`;
}
async function demoPage(id, style, variant = "student") {
  const demo = await load(`demo-${id}`), ready = GUIDE.data.index.styles;
  const s = demo.plain ? { id: "none", themes: [] } : ready.find((x) => x.id === style) || ready[0], pages = demo.pages[s.id]?.[variant];
  const mode = variant === "teacher" ? "teacher" : "student", theme = ["student", "teacher"].includes(variant) ? "" : `,theme=${variant}`;
  const source = demo.plain ? (mode === "teacher" ? demo.source.replace("\\teacherfalse", "\\teachertrue") : demo.source)
    : demo.source.replace("style=none,mode=student", `style=${s.id},mode=${mode}${theme}`);
  const pick = (label, rows) => `<div class="picks"><span>${label}</span>${rows.map(([to, name, on]) => `<button type="button" data-go="${to}" aria-pressed="${on}">${esc(name)}</button>`).join("")}</div>`;
  const at = (st, v) => `/demo/${id}/${st}/${v}`;
  return `<h1>${esc(demo.title)}</h1><p class="lead">${esc(demo.about)}</p>
${demo.plain ? "" : `<div class="picks"><label><span>Kiểu sách</span><select data-goto>${ready.map((x) => `<option value="${at(x.id, mode)}"${x === s ? " selected" : ""}>${esc(x.meaning)}</option>`).join("")}</select></label></div>`}
${demo.modes.length > 1 ? pick("Bản", [[at(s.id, "student"), "Học sinh", mode === "student"], [at(s.id, "teacher"), "Giáo viên", mode === "teacher"]]) : ""}
${mode === "student" && s.themes.length > 1 ? pick("Bảng màu", s.themes.map((t, i) => [at(s.id, i ? t : "student"), t, i ? variant === t : variant === "student"])) : ""}
<div class="demo"><div><div class="cap"><span>${esc(id)}.tex</span><button type="button" data-copy>Sao chép</button></div><pre>${tex(source)}</pre></div>
<div class="pages">${pages ? pages.map((f, i) => shot(`demo-${id}/${s.id}`, f, `Trang ${i + 1}`)).join("") : '<p class="none">Chưa có kết quả: bản này dựng không qua TeX.</p>'}</div></div>`;
}

/* --- tra mã cho nhà phát triển --- */
const sourceLink = (url, text) => `<a class="src" href="${url}">${esc(text)}</a>`;
function functionList() {
  const { modules, short } = GUIDE.data.index, packs = [...new Set(modules.map((m) => m.package))];
  return `<h1>Danh sách hàm</h1><p class="lead">${modules.reduce((n, m) => n + m.count, 0)} hàm và lệnh có tài liệu trong mã nguồn TeX-Compute. Mô tả giữ nguyên tiếng Anh như trong tệp <code>.dtx</code>.</p>
<p>Biết tên thì gõ vào ô tìm kiếm, nhanh hơn.</p>
${packs.map((p) => `<h2><code>${p}</code></h2><div class="scroll"><table>${modules.filter((m) => m.package === p).map((m) => `<tr><td class="key"><a href="${href("dev", "ham", m.id)}"><code>${m.id}</code></a></td><td>${m.title}</td><td class="opt">${m.count} mục</td></tr>`).join("")}</table></div>`).join("")}`;
}
async function functionPage(id) {
  const m = await load(`ham-${id}`), blob = m.url;
  return `<h1>${m.title}</h1><p class="lead">${sourceLink(blob, m.file)}, ${m.functions.reduce((n, f) => n + f.names.length, 0)} mục.</p>
${m.functions.map((f) => `<section class="fn"><h2>${f.names.map(([name, line]) => `<a class="src" href="${blob}#L${line}" title="Dòng ${line}">${esc(name)}</a>`).join("")}</h2>
<p class="marks">${f.expandable ? "<span>Khai triển được</span>" : ""}${f.branches ? "<span>Có nhánh TF</span>" : ""}${sourceLink(`${blob}#L${f.line}`, `Tài liệu, dòng ${f.line}`)}</p>
${f.syntax ? `<pre>${tex(f.syntax)}</pre>` : ""}<p>${f.about}</p></section>`).join("")}`;
}
async function keyList() {
  const rows = await load("dev-keys");
  return `<h1>Bảng khóa</h1><p class="lead">${rows.length} khóa của TeX-Compute. Một khóa có cùng nghĩa ở mọi đối tượng dùng nó.</p>
<div class="scroll"><table><tr><th>Khóa</th><th>Ý nghĩa</th><th>Nhận</th><th>Dùng ở</th></tr>${rows.map((k) => `<tr><td class="key"><a class="src" href="${k.url}"><code>${esc(k.key)}</code></a></td><td>${first(k.about)}</td>
<td class="opt">${esc(k.type)}${k.default !== "" ? `; mặc định <code>${esc(k.default)}</code>` : ""}${k.values.length ? `<details><summary>${k.values.length} giá trị</summary>${k.values.map((v) => `<code>${esc(v)}</code>`).join(", ")}</details>` : ""}</td>
<td class="opt">${k.users.length > 3 ? `<details><summary>${k.users.length} đối tượng</summary>${k.users.map(([n, to]) => `<a href="#${to}">${esc(n)}</a>`).join(", ")}</details>` : k.users.map(([n, to]) => `<a href="#${to}">${esc(n)}</a>`).join(", ") || "khóa chung của mọi lệnh"}</td></tr>`).join("")}</table></div>`;
}
const styleSelect = (base, now) => `<div class="picks"><label><span>Kiểu sách</span><select data-goto>${GUIDE.data.index.styles.map((s) => `<option value="${base}/${s.id}"${s.id === now ? " selected" : ""}>${esc(s.meaning)}</option>`).join("")}</select></label></div>`;
const chosenStyle = (id) => GUIDE.data.index.styles.find((s) => s.id === id) || GUIDE.data.index.styles[0];
async function contractPage(style) {
  const { rows, adapters } = await load("dev-contract"), s = chosenStyle(style), a = adapters[s.id];
  return `<h1>Hợp đồng Book*</h1><p class="lead">Mỗi lệnh có một chỗ khai, một cách vẽ dự phòng và cách vẽ riêng của từng kiểu sách.</p>${styleSelect("/dev/hop-dong", s.id)}
<div class="scroll"><table><tr><th>Lệnh</th><th>Việc</th><th>Khai ở</th><th>Vẽ dự phòng</th><th>Vẽ ở kiểu này</th></tr>${rows.map((r) => `<tr><td class="key"><a href="${href("kieu-sach", "lenh-chung", r.id)}"><code>${r.command}</code></a></td><td>${first(r.about)}</td><td>${sourceLink(r.url, "contract.toml")}</td><td>${sourceLink(r.fallback, "bản dự phòng")}</td>
<td>${a.lines[r.id] ? sourceLink(`${a.url}#L${a.lines[r.id]}`, `${a.file}:${a.lines[r.id]}`) : "dùng bản dự phòng"}</td></tr>`).join("")}</table></div>`;
}
async function sourceMap(style) {
  const s = chosenStyle(style), map = await load(`map-${s.id}`);
  return `<h1>Mã nguồn kiểu sách</h1><p class="lead">Mọi tên công khai của <code>${s.id}</code> và dòng định nghĩa.</p>${styleSelect("/dev/ma-nguon", s.id)}
${map.groups.map((g) => `<h2>${g.title}</h2><div class="scroll"><table>${g.rows.map(([name, where, url]) => `<tr><td class="key"><code>${esc(name)}</code></td><td>${sourceLink(url, where)}</td></tr>`).join("")}</table></div>`).join("")}`;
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
  if (area === "tinh-toan" && rest[0] === "theme-hinh") return themePages(rest[1], rest[2]);
  if (area === "tinh-toan") return !rest.length ? computeList() : index.compute.some((p) => p.ready && p.name === rest[0]) ? computeObject(rest[0], rest[1] || index.compute.find((p) => p.name === rest[0]).objects[0].name) : missing();
  if (area === "kieu-sach") return !rest.length ? styleList() : rest[0] === "lenh-chung" ? (rest[1] ? commandPage(rest[1]) : commandList()) : rest[0] === "lenh-rieng" ? (rest[1] ? topicPage(rest[1]) : comparePage()) : index.styles.some((s) => s.id === rest[0]) ? stylePage(...rest) : missing();
  if (area === "demo") return !rest.length ? demoList() : index.demos.some((d) => d.id === rest[0]) ? demoPage(...rest) : missing();
  if (area === "dev" && rest[0] === "ham") return !rest[1] ? functionList() : index.modules.some((m) => m.id === rest[1]) ? functionPage(rest[1]) : missing();
  if (area === "dev" && rest[0] === "khoa") return keyList();
  if (area === "dev" && rest[0] === "hop-dong") return contractPage(rest[1]);
  if (area === "dev" && rest[0] === "ma-nguon") return sourceMap(rest[1]);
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
  const here = area === "dev" && !rest.length ? `/dev/${lead}` : `/${[area, ...rest.slice(0, area === "tinh-toan" || ["lenh-chung", "lenh-rieng", "ham"].includes(rest[0]) ? 2 : 1)].filter(Boolean).join("/")}`;
  $("#nav").innerHTML = AREAS.map(([id, label]) => `<a href="#/${id}"${id === area ? ' aria-current="page"' : ""}>${label}</a>`).join("");
  app.innerHTML = area ? `<div class="with-side"><aside class="side" id="side"><div>${side(area, here)}</div></aside><main id="main" tabindex="-1">${page}</main></div>`
    : `<aside class="side home" id="side" hidden><div><div class="areas">${areas("")}</div></div></aside><main id="main" class="wide" tabindex="-1">${page}</main>`;
  for (const pre of app.querySelectorAll(".body pre.tex")) if (!pre.children.length) pre.innerHTML = tex(pre.textContent);
  for (const table of app.querySelectorAll(".body>table")) { const box = document.createElement("div"); box.className = "scroll"; table.replaceWith(box); box.append(table); }
  const now = $("#side a[aria-current]:not(.areas a)", app), list = now?.closest("#side>div");
  if (list && now.offsetTop > list.clientHeight - 80) list.scrollTop = now.offsetTop - list.clientHeight / 2;
  document.title = area ? `${$("h1", app).textContent} · TeX Guide` : "TeX Guide";
  $("#open-menu").setAttribute("aria-expanded", "false");
  const same = (p) => p.split("/").slice(0, /\/[^/]+-\d[^/]*\/lenh-rieng\//.test(p) ? 5 : /\/(lenh-chung|lenh-rieng|ham|theme-hinh)\//.test(p) ? 4 : 3).join("/");
  if (same(path) !== same(last)) { scrollTo(0, 0); if (last) $("#main").focus({ preventScroll: true }); }
  last = path;
}

/* --- tìm kiếm --- */
const plain = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d");
let hits = [], chosen = 0;
function search() {
  const words = plain($("#query").value).split(/\s+/).filter(Boolean), phrase = words.join(" ");
  const score = (row) => { const name = plain(row[1]), all = name + " " + plain(row[2]); return words.every((w) => all.includes(w)) ? (name.replace(/^\\/, "") === phrase.replace(/^\\/, "") ? 0 : name.startsWith(phrase) ? 1 : name.includes(phrase) ? 2 : all.includes(phrase) ? 3 : 4) : -1; };
  hits = words.length ? GUIDE.data.index.search.map((r) => [score(r), r]).filter((x) => x[0] >= 0).sort((a, b) => a[0] - b[0]).slice(0, 30).map((x) => x[1]) : [];
  chosen = 0;
  $("#hits").innerHTML = hits.map((r, i) => `<a href="#${r[3]}" class="${i ? "" : "on"}"><span>${r[0]}</span><div>${["Lệnh", "Khóa", "Hàm"].includes(r[0]) ? `<code>${esc(r[1])}</code>` : esc(r[1])}<small>${esc(r[2])}</small></div></a>`).join("")
    || `<p>${words.length ? "Không thấy mục nào. Thử từ ngắn hơn." : "Gõ có dấu hay không dấu đều được."}</p>`;
}
function openSearch() { $("#query").value = ""; search(); $("#search").showModal(); $("#query").focus(); }

/* --- sự kiện chung --- */
document.addEventListener("click", async (event) => {
  const at = (q) => event.target.closest(q);
  let node;
  if ((node = at("[data-copy]"))) {
    const text = node.closest(".cap").nextElementSibling.textContent;
    try { await navigator.clipboard.writeText(text); } catch { const area = document.createElement("textarea"); area.value = text; document.body.append(area); area.select(); document.execCommand("copy"); area.remove(); }
    node.textContent = "Đã chép"; setTimeout(() => { node.textContent = "Sao chép"; }, 1500);
  } else if ((node = at("[data-filter] button"))) {
    for (const b of node.parentNode.querySelectorAll("button")) b.setAttribute("aria-pressed", b === node);
    for (const f of document.querySelectorAll(".covers figure")) f.hidden = Boolean(node.dataset.kind) && f.dataset.kind !== node.dataset.kind;
  } else if ((node = at("[data-hues] button"))) {
    for (const b of node.parentNode.querySelectorAll("button")) b.setAttribute("aria-pressed", b === node);
    for (const f of document.querySelectorAll(".themes figure")) f.hidden = Boolean(node.dataset.hue) && f.dataset.hue !== node.dataset.hue;
    for (const row of document.querySelectorAll(".theme-row")) row.hidden = !$("figure:not([hidden])", row);
  } else if ((node = at("[data-matrix] button"))) {
    for (const b of node.parentNode.querySelectorAll("button")) b.setAttribute("aria-pressed", b === node);
    const picked = (name) => $(`[data-matrix] button[data-${name}][aria-pressed=true]`).dataset[name], kind = picked("kind"), spread = picked("spread"), box = $(".matrix");
    box.classList.toggle("wide-names", picked("cell") === "names");
    for (const x of box.querySelectorAll("[data-kind]")) x.hidden = Boolean(kind) && x.dataset.kind !== kind;
    for (const row of box.querySelectorAll("tr[data-spread]")) row.hidden = (Boolean(spread) && row.dataset.spread !== spread) || ![...row.querySelectorAll("td[data-kind]:not([hidden])")].some((x) => x.firstChild);
    for (const body of box.querySelectorAll("tbody")) body.hidden = !$("tr[data-spread]:not([hidden])", body);
  } else if ((node = at("[data-zoom]"))) { $("#zoom img").src = node.dataset.zoom; $("#zoom img").alt = $("img", node).alt; $("#zoom").showModal(); $("#zoom").scrollTop = 0; }
  else if ((node = at("[data-go]"))) location.hash = node.dataset.go;
  else if (at("#open-search")) openSearch();
  else if (at("#close-zoom") || event.target.matches("dialog")) event.target.closest("dialog").close();
  else if (at("#open-menu")) { const open = $("#side").classList.toggle("open"); $("#side").hidden = false; $("#open-menu").setAttribute("aria-expanded", open); scrollTo(0, 0); }
  else if ((node = at("#hits a, #side a")) && node.hash === location.hash) route();
});
document.addEventListener("change", async ({ target }) => {
  if (target.matches("[data-goto]")) location.hash = target.value;
  if (target.matches("[data-figure]")) for (const box of document.querySelectorAll("[data-images]")) box.innerHTML = themeImage(JSON.parse(box.dataset.images)[target.value], box.dataset.label);
  if (target.matches("[data-style]")) {
    const all = (await load("book")).flatMap((c) => c.examples), style = GUIDE.data.index.styles.find((s) => s.id === target.value);
    document.querySelectorAll("[data-book]").forEach((box) => {   // đổi một chỗ thì mọi ví dụ trên trang đổi theo
      $("[data-style]", box).value = target.value;
      $(".out", box).innerHTML = bookImage(all.find((x) => x.key === box.dataset.book), style);
    });
  }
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
  if (event.key === "Escape") { event.preventDefault(); $("#search").close(); }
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
