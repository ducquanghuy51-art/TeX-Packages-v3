-- tsbook-index.lua: xếp chỉ mục theo thứ tự chữ Việt, gộp trang liền nhau.
-- So từng tiếng: chữ cái trước (a, ă, â, b, c, d, đ, e, ê...), dấu thanh sau (ngang, huyền, hỏi, ngã, sắc, nặng).
local M = {}

local ORDER = "a ă â b c d đ e ê f g h i j k l m n o ô ơ p q r s t u ư v w x y z"
local UPPER = "A Ă Â B C D Đ E Ê F G H I J K L M N O Ô Ơ P Q R S T U Ư V W X Y Z"
local TONED = {   -- mỗi dòng: chữ không dấu rồi huyền, hỏi, ngã, sắc, nặng
  "a à ả ã á ạ", "ă ằ ẳ ẵ ắ ặ", "â ầ ẩ ẫ ấ ậ", "e è ẻ ẽ é ẹ", "ê ề ể ễ ế ệ", "i ì ỉ ĩ í ị",
  "o ò ỏ õ ó ọ", "ô ồ ổ ỗ ố ộ", "ơ ờ ở ỡ ớ ợ", "u ù ủ ũ ú ụ", "ư ừ ử ữ ứ ự", "y ỳ ỷ ỹ ý ỵ",
  "A À Ả Ã Á Ạ", "Ă Ằ Ẳ Ẵ Ắ Ặ", "Â Ầ Ẩ Ẫ Ấ Ậ", "E È Ẻ Ẽ É Ẹ", "Ê Ề Ể Ễ Ế Ệ", "I Ì Ỉ Ĩ Í Ị",
  "O Ò Ỏ Õ Ó Ọ", "Ô Ồ Ổ Ỗ Ố Ộ", "Ơ Ờ Ở Ỡ Ớ Ợ", "U Ù Ủ Ũ Ú Ụ", "Ư Ừ Ử Ữ Ứ Ự", "Y Ỳ Ỷ Ỹ Ý Ỵ",
}
local CHAR = "[\0-\127\194-\244][\128-\191]*"
local rank, tone, capital = {}, {}, {}   -- rank: chữ cái 100 trở lên, chữ số 1 đến 10

for d = 0, 9 do rank[tostring(d)] = d + 1 end
for _, list in ipairs { ORDER, UPPER } do
  local n = 100
  for c in list:gmatch("%S+") do rank[c] = n; n = n + 1 end
end
do
  local n = 100
  for c in UPPER:gmatch("%S+") do capital[n] = c; n = n + 1 end
end
for _, row in ipairs(TONED) do
  local n, base = 0
  for c in row:gmatch("%S+") do
    base = base or c
    rank[c], tone[c] = rank[base], n
    n = n + 1
  end
end

-- "$f(x)$ liên \textbf{tục}" -> danh sách tiếng, mỗi tiếng có hạng các chữ và dấu thanh.
function M.key(text)
  local words, word = {}, nil
  text = text:gsub("\\%a+%s*", "")
  for c in text:gmatch(CHAR) do
    if rank[c] then
      if not word then word = { tone = 0 }; words[#words + 1] = word end
      word[#word + 1] = rank[c]
      if (tone[c] or 0) > 0 then word.tone = tone[c] end
    elseif c:match("[%s~%-]") then
      word = nil
    end
  end
  return words
end

local function compare(a, b)   -- âm, 0, dương
  for i = 1, math.max(#a, #b) do
    local x, y = a[i], b[i]
    if not x then return -1 elseif not y then return 1 end
    for j = 1, math.max(#x, #y) do
      if x[j] ~= y[j] then return (x[j] or 0) - (y[j] or 0) end
    end
    if x.tone ~= y.tone then return x.tone - y.tone end
  end
  return 0
end

local function before(a, b)
  local d = compare(a.key, b.key)
  if d ~= 0 then return d < 0 end
  return a.text < b.text
end

local root

local function node(text, key) return { text = text, key = key, pages = {}, see = {}, list = {}, by = {} } end

function M.clear() root = node("", {}) end

local function split(text)
  local parts = {}
  for part in (text .. "!"):gmatch("([^!]*)!") do parts[#parts + 1] = part:match("^%s*(.-)%s*$") end
  return parts
end

local function add_page(n, page)
  local last = n.pages[#n.pages]
  if last and (last[2] == page or (tonumber(page) and tonumber(last[2]) and tonumber(page) <= tonumber(last[2]))) then return end
  if last and tonumber(page) and tonumber(last[2]) and tonumber(page) == tonumber(last[2]) + 1 then
    last[2] = page
  else
    n.pages[#n.pages + 1] = { page, page }
  end
end

function M.add(entry, sort, see, range, page)
  local parts, keys, n = split(entry), split(sort), root
  for i, text in ipairs(parts) do
    local child = n.by[text]
    if not child then
      local by = #keys == #parts and keys[i] ~= "" and keys[i] or text
      child = node(text, M.key(by))
      n.by[text], n.list[#n.list + 1] = child, child
    end
    n = child
  end
  if see ~= "" then
    for _, old in ipairs(n.see) do if old == see then return end end
    n.see[#n.see + 1] = see
    return
  end
  add_page(n, page)
  if range == "begin" then
    n.open = #n.pages
  elseif range == "end" and n.open then
    n.pages[n.open][2] = page
    for i = #n.pages, n.open + 1, -1 do n.pages[i] = nil end
    n.open = nil
  end
end

local function pages_of(n)
  local out = {}
  for _, p in ipairs(n.pages) do out[#out + 1] = p[1] == p[2] and p[1] or p[1] .. "–" .. p[2] end
  return table.concat(out, ", ")
end

-- Gọi group(chữ cái) khi sang chữ mới ("" cho số và ký hiệu), entry(cấp, mục, trang, xem) cho từng mục.
function M.walk(group, entry)
  local function visit(n, level)
    table.sort(n.list, before)
    for _, child in ipairs(n.list) do
      if level == 1 then
        local first = child.key[1] and child.key[1][1]
        local letter = first and capital[first] or ""
        if letter ~= n.letter then n.letter = letter; group(letter) end
      end
      entry(level, child.text, pages_of(child), table.concat(child.see, ", "))
      visit(child, level + 1)
    end
  end
  visit(root, 1)
end

function M.print()
  M.walk(function(letter) tex.sprint("\\BookIndexGroupItem{" .. letter .. "}") end,
    function(level, text, pages, see)
      tex.sprint(("\\BookIndexEntryItem{%d}{"):format(level) .. text .. "}{" .. pages .. "}{" .. see .. "}")
    end)
end

M.clear()
return M
