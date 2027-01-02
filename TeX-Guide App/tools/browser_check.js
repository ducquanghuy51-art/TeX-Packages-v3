// Mở mọi trang của app đã dựng, ở khổ máy tính và điện thoại. Báo lỗi JavaScript, ảnh hỏng, tràn ngang.
// Dùng: node browser_check.js <thư mục app> [thư mục ảnh chụp] [--draft]
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path"), vm = require("vm");

const args = process.argv.slice(2).filter((x) => !x.startsWith("--")), draft = process.argv.includes("--draft");
const root = path.resolve(args[0]), shots = args[1];
const box = { data: {}, put(name, value) { this.data[name] = value; } };
for (const file of fs.readdirSync(path.join(root, "data"))) vm.runInNewContext(fs.readFileSync(path.join(root, "data", file), "utf8"), { GUIDE: box });
const index = box.data.index;
const routes = new Set(["/", "/tinh-toan", "/kieu-sach", "/demo", "/dev", "/kieu-sach/lenh-chung", "/kieu-sach/lenh-rieng", ...index.search.map((r) => r[3])]);
for (const tab of ["", "/dung-chung", "/dong-bo", "/sua-theme"]) routes.add(`/tinh-toan/theme-hinh${tab}`);
for (const t of box.data.themes.themes) for (const x of t.looks.slice(1)) routes.add(`/tinh-toan/theme-hinh/${t.id}/${x.id}`);
for (const s of index.styles) {
  for (const tab of ["bang-mau", "hai-ban", "tuy-chon", "cach-dung", "lenh-rieng"]) routes.add(`/kieu-sach/${s.id}/${tab}`);
  for (const d of index.demos.filter((x) => !x.plain)) for (const v of ["student", "teacher", ...s.themes.slice(1)]) routes.add(`/demo/${d.id}/${s.id}/${v}`);
}
for (const d of index.demos.filter((x) => x.plain)) for (const v of d.modes) routes.add(`/demo/${d.id}/none/${v}`);
for (const s of index.styles) routes.add(`/dev/hop-dong/${s.id}`).add(`/dev/ma-nguon/${s.id}`);
const PICK = { "/dev/ham/tccore-rat": "ham", "/dev/khoa": "khoa", "/dev/hop-dong/notebook-07-cornell": "hop-dong", "/dev/kien-truc": "kien-truc", "/demo/phieu-xac-suat/none/teacher": "demo-tinh-toan", "/": "tong-quan", "/tinh-toan/fastprob/Tree": "trang-lenh", "/tinh-toan/fastfunc/Function": "ham-so", "/kieu-sach": "tu-sach", "/kieu-sach/lenh-chung/example": "lenh-chung", "/kieu-sach/lenh-rieng": "so-lenh-rieng", "/kieu-sach/lenh-rieng/tieu-su": "so-mot-nhu-cau", "/kieu-sach/topic-06-olympiad/tuy-chon": "tuy-chon", "/dev": "nha-phat-trien", "/tinh-toan/theme-hinh": "theme-sach", "/tinh-toan/theme-hinh/dung-chung": "theme-chung", "/tinh-toan/theme-hinh/dong-bo": "theme-dong-bo", "/tinh-toan/theme-hinh/sua-theme": "theme-sua", "/tinh-toan/theme-hinh/solution-03-thpt": "theme-mot-sach", "/tinh-toan/theme-hinh/school-14-igcse-topics/chuong-3": "theme-chuong", "/tinh-toan/bat-dau": "bat-dau",
  "/kieu-sach/university-01-stewart/bang-mau": "bang-mau", "/demo/ham-so/exam-04-thpt/teacher": "demo", "/kieu-sach/notebook-07-cornell/lenh-rieng": "lenh-rieng", "/kieu-sach/university-01-stewart/lenh-rieng": "stewart-lenh-rieng", "/kieu-sach/university-01-stewart/lenh-rieng/sttwocolsol": "stewart-mot-lenh" };

(async () => {
  const browser = await chromium.launch(), problems = [];
  if (shots) fs.mkdirSync(shots, { recursive: true });
  await Promise.all([["may-tinh", 1360, 900], ["dien-thoai", 390, 844]].map(async ([label, width, height]) => {
    const page = await browser.newPage({ viewport: { width, height } });
    let now = "";
    page.on("pageerror", (e) => problems.push(`${label} ${now}: ${e.message}`));
    page.on("console", (m) => m.type() === "error" && problems.push(`${label} ${now}: ${m.text()}`));
    await page.goto("file://" + path.join(root, "index.html"));
    await page.waitForFunction(() => document.querySelector("#foot").textContent);
    for (now of routes) {
      await page.evaluate((r) => { document.querySelector("#main").dataset.old = 1; if (location.hash === "#" + r) route(); else location.hash = r; }, now);
      await page.waitForFunction(() => !document.querySelector("#main").dataset.old);
      const found = await page.evaluate(async (strict) => {
        const images = [...document.querySelectorAll("#app img")];
        images.forEach((x) => { x.loading = "eager"; });
        await Promise.all(images.map((x) => x.complete ? 0 : new Promise((done) => { x.onload = x.onerror = done; })));
        await document.fonts.ready;
        const bad = images.filter((x) => !x.naturalWidth).map((x) => "ảnh hỏng " + x.getAttribute("src"));
        const over = document.documentElement.scrollWidth - innerWidth;
        if (over > 0) bad.push(`tràn ngang ${over}px`);
        if (/^Không có/.test(document.querySelector("h1").textContent)) bad.push(document.querySelector("#main").textContent.trim());
        if (strict && document.querySelector("#main .none")) bad.push("thiếu kết quả biên dịch");
        for (const a of document.querySelectorAll("#app a[href^='#/']")) if (!a.dataset.seen) (window.links ??= new Set()).add(a.getAttribute("href").slice(1));
        return bad;
      }, !draft);
      problems.push(...found.map((x) => `${label} ${now}: ${x}`));
      if (shots && PICK[now]) await page.screenshot({ path: path.join(shots, `${label}-${PICK[now]}.png`), fullPage: true });
    }
    for (const link of await page.evaluate(() => [...(window.links || [])])) {
      now = link;
      await page.evaluate((r) => { document.querySelector("#main").dataset.old = 1; if (location.hash === "#" + r) route(); else location.hash = r; }, link);
      await page.waitForFunction(() => !document.querySelector("#main").dataset.old);
      if (await page.evaluate(() => /^Không có/.test(document.querySelector("h1").textContent))) problems.push(`${label}: liên kết chết ${link}`);
    }
    now = "bảng đối chiếu";
    await page.evaluate(() => { location.hash = "/kieu-sach/lenh-rieng"; });
    await page.waitForSelector(".matrix");
    const visible = (q) => page.locator(`.matrix ${q}`).evaluateAll((all) => all.filter((x) => x.offsetParent).length);
    const every = await visible("tr[data-spread]");
    await page.click('[data-spread="3"]:is(button)');
    const many = await visible("tr[data-spread]");
    await page.click('[data-cell="names"]');
    if (!(many > 0 && many < every) || !(await visible(".names")) || await visible(".count")) problems.push(`${label}: nút lọc của bảng đối chiếu không chạy (${many}/${every} dòng)`);
    if (shots) await page.screenshot({ path: path.join(shots, `${label}-so-ten-lenh.png`) });
    await page.click('[data-kind="Đại học"]:is(button)');
    if ((await visible("thead th")) !== 2 + index.styles.filter((s) => s.group === "Đại học").length) problems.push(`${label}: lọc kiểu sách của bảng đối chiếu không chạy`);
    if (!draft) {
      now = "theme của hình";
      await page.evaluate(() => { location.hash = "/tinh-toan/theme-hinh"; });
      await page.waitForSelector("[data-figure]");
      const cards = () => page.locator(".themes figure").evaluateAll((all) => all.filter((x) => x.offsetParent).length), all = await cards();
      await page.selectOption("[data-figure]", "ven");
      if (!/-ven\.webp$/.test(await page.locator(".themes img").first().getAttribute("src"))) problems.push(`${label}: đổi hình mẫu của theme không chạy`);
      await page.locator("[data-hues] button").nth(1).click();
      if (!((await cards()) > 0 && (await cards()) < all)) problems.push(`${label}: lọc theme theo màu không chạy`);
    }
    now = "tìm kiếm";
    await page.click("#open-search");
    await page.fill("#query", "so do cay");
    if (!(await page.locator("#hits a").count())) problems.push(`${label}: tìm 'so do cay' không ra kết quả`);
    for (const [word, first] of [["dao ham", "/tinh-toan/fastfunc/Calculus"], ["fastgeo", "/tinh-toan/fastgeo"], ["quy hoach", "/tinh-toan/fastlinalg"], ["tc_rat_add", "/dev/ham/tccore-rat"], ["kien truc", "/dev/kien-truc"], ["BookQuestion", "/kieu-sach/lenh-chung/question"]]) {
      await page.fill("#query", word);
      const got = await page.locator("#hits a").evaluateAll((a) => a.length ? a[0].getAttribute("href").slice(1) : "không có");
      if (got !== first) problems.push(`${label}: tìm '${word}' ra ${got}, đáng lẽ ${first}`);
    }
    await page.fill("#query", "so do cay");
    if (shots) await page.screenshot({ path: path.join(shots, `${label}-tim-kiem.png`) });
    await page.close();
  }));
  await browser.close();
  console.log([...new Set(problems)].slice(0, 40).map((x) => "LỖI " + x).join("\n") || `ĐẠT: ${routes.size} trang ở hai khổ màn hình`);
  process.exit(problems.length ? 1 : 0);
})();
