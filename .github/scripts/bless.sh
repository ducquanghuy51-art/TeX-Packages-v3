#!/usr/bin/env bash
# Sinh tệp .tlg cho test mới hoặc figures.md5 cho ảnh chuẩn (Phụ lục C9).
# Thông điệp commit chứa một hay nhiều thẻ:
#   [bless <pdftex|xetex|luatex> <Gói> <test1> <test2> ... | all]
#   [bless images <Gói>]
# Kết quả nằm ở nhánh ci-report, thư mục bless/<nhánh>/<Gói>/.
set -eu
lines="$(printf '%s' "$MESSAGE" | grep -o '\[bless [A-Za-z0-9 _,.-]*\]' | tr -d '[]' || true)"
[ -n "$lines" ] || exit 0
lib="TeX-Compute Library"
mkdir -p "${RUNNER_TEMP}/bless"

while read -r _ mode packages names <&3; do
  IFS=',' read -ra pkg_list <<<"$packages"
  for package in "${pkg_list[@]}"; do
    [ -d "$lib/$package" ] || { echo "không có gói $package"; exit 1; }
    out="${RUNNER_TEMP}/bless/$package"
    mkdir -p "$out"

    if [ "$mode" = "images" ]; then
      echo "=== IMAGES $package ==="
      (cd "$lib/core" && l3build unpack)
      if [ "$package" != "core" ]; then
        (cd "$lib/$package" && l3build unpack)
      fi
      if python "$lib/tools/images.py" --package "$package" --update --out-dir "$out"; then
        cp "$lib/$package/testfiles/figures.md5" "$out/"
      else
        echo "IMAGES_FAILED=$package"
      fi
      continue
    fi

    case "$mode" in pdftex|xetex|luatex) ;; *) echo "engine lạ: $mode"; exit 1;; esac
    (
      cd "$lib/$package"
      if [ "$names" = "all" ]; then
        tlist="$(ls testfiles/*.lvt | xargs -n1 basename | sed 's/\.lvt$//' | tr '\n' ' ')"
      else
        tlist="$names"
      fi
      echo "=== Blessing $package ($mode): $tlist ==="
      l3build save -e "$mode" $tlist
      for n in $tlist; do
        if [ "$mode" = pdftex ]; then cp "testfiles/$n.tlg" "$out/"; else cp "testfiles/$n.$mode.tlg" "$out/"; fi
      done
    )
  done
done 3<<<"$lines"
echo "BLESS_DIR=${RUNNER_TEMP}/bless" >> "$GITHUB_ENV"
