#!/usr/bin/env bash
# Gửi báo cáo job lên nhánh `ci-report` để người làm (hay subagent) đọc bằng git, không cần API.
# Dùng: report.sh <tên-job> <tệp-log> <trạng-thái>
set -u
job="$1"; log="$2"; status="$3"
branch="${GITHUB_REF_NAME//\//_}"
lib="TeX-Compute Library"
out="$(mktemp)"
{
  echo "status: $status"; echo "sha: $GITHUB_SHA"; echo "job: $job"; echo
  [ -f "$log" ] && tail -n 400 "$log"
  for f in "$lib"/*/build/test*/*.fc "$lib"/*/build/test*/*.diff; do
    [ -f "$f" ] && { echo; echo "=== $f"; head -80 "$f"; }
  done
} > "$out"
dir="$(mktemp -d)"
url="https://x-access-token:${GITHUB_TOKEN}@github.com/${GITHUB_REPOSITORY}.git"
# Hàng chục job cùng đẩy một nhánh: thử nhiều lần, trễ ngẫu nhiên để không va nhau mãi.
for try in $(seq 25); do
  rm -rf "$dir/rb"
  if ! git clone -q --depth 1 --branch ci-report "$url" "$dir/rb" 2>/dev/null; then
    mkdir "$dir/rb"; git -C "$dir/rb" init -q -b ci-report; git -C "$dir/rb" remote add origin "$url"
  fi
  mkdir -p "$dir/rb/reports/$branch"
  cp "$out" "$dir/rb/reports/$branch/$job.txt"
  if [ -n "${BLESS_DIR:-}" ] && [ -d "$BLESS_DIR" ]; then
    mkdir -p "$dir/rb/bless/$branch"; cp -r "$BLESS_DIR"/. "$dir/rb/bless/$branch/"
  fi
  if [ -n "${PREVIEW_DIR:-}" ] && [ -d "$PREVIEW_DIR" ]; then
    mkdir -p "$dir/rb/previews/$branch"
    # PREVIEW_REPLACE=<thư mục con>: xóa bản cũ trước, để tệp của lượt trước không lẫn vào.
    [ -n "${PREVIEW_REPLACE:-}" ] && rm -rf "$dir/rb/previews/$branch/$PREVIEW_REPLACE"
    cp -r "$PREVIEW_DIR"/. "$dir/rb/previews/$branch/"
    {
      echo "# Xem trước PDF và ảnh render (tự động từ CI)"
      echo
      echo "Cập nhật từ nhánh \`$branch\` (job \`$job\`, sha \`${GITHUB_SHA:0:7}\`)."
      echo
      (cd "$dir/rb/previews" && find . -type f \( -name '*.pdf' -o -name '*.png' \) | sed 's|^\./||' | sort | while IFS= read -r rel; do
        echo "- [$rel]($rel)"
      done)
    } > "$dir/rb/previews/README.md"
  fi
  # Nhánh chỉ giữ một commit (plan-017): commit mới không có cha, thay hẳn bản vừa tải.
  # --force-with-lease từ chối nếu job khác đã đẩy xen vào; khi đó tải lại và ghép lại từ đầu.
  git -C "$dir/rb" add -A
  old="$(git -C "$dir/rb" rev-parse -q --verify HEAD || true)"
  tree="$(git -C "$dir/rb" write-tree)"
  new="$(git -C "$dir/rb" -c user.name=ci -c user.email=ci@example.invalid commit-tree "$tree" -m "report $branch $job")"
  if [ -n "$new" ] && git -C "$dir/rb" push -q --force-with-lease="ci-report:$old" origin "$new:refs/heads/ci-report"; then
    if [ -n "${GITHUB_STEP_SUMMARY:-}" ] && [ -n "${PREVIEW_DIR:-}" ] && [ -d "$PREVIEW_DIR" ]; then
      {
        echo "### Xem trực tiếp PDF / ảnh render (\`$branch\`)"
        (cd "$PREVIEW_DIR" && find . -type f \( -name '*.pdf' -o -name '*.png' \) | sed 's|^\./||' | sort | while IFS= read -r rel; do
          echo "- [$rel](https://github.com/${GITHUB_REPOSITORY}/blob/ci-report/previews/${branch}/${rel})"
        done)
      } >> "$GITHUB_STEP_SUMMARY"
    fi
    exit 0
  fi
  sleep $((RANDOM % 10 + 2))
done
# Không im lặng: báo cáo cũ còn nằm trên ci-report sẽ bị đọc nhầm là kết quả mới.
echo "::error::không đẩy được báo cáo $job lên ci-report"
exit 1
