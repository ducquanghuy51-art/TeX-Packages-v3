% school-13-secondary-math.cls — class sách Toán trung học. Đặc tả: design/master-spec.md.
\NeedsTeXFormat{LaTeX2e}[2022/06/01]
\ProvidesClass{school-13-secondary-math}[2026/11/29 v0.1 mcs textbook class]

\RequirePackage{iftex}
\RequireLuaTeX % ADR-001

\RequirePackage{tsoptions}   % bảy tùy chọn chung; giá trị đầu là mặc định
\BookPackageOptions{mode={student}, output={screen}, theme={default},
  locale={en}, paper={210x275,195x255}, fonts={free}, draft={false}}

% Khổ giấy (ADR-003). 210x275 là khổ làm việc; khổ in thật chưa kiểm chứng.
\newcommand*\mcs@paperw{210mm}
\newcommand*\mcs@paperh{275mm}
\BookIfPackageOptionTF{paper}{195x255}{\def\mcs@paperw{195mm}\def\mcs@paperh{255mm}}{}

\LoadClass[10pt,twoside,openany]{book}

\setlength\paperwidth{\mcs@paperw}
\setlength\paperheight{\mcs@paperh}

\RequirePackage{mcs-core}

% GEO-TEXT, GEO-BODY. Toạ độ dọc neo từ mép trên.
\RequirePackage{geometry}
\geometry{
  paperwidth=\mcs@paperw, paperheight=\mcs@paperh,
  inner=\mcs@d{geo/inner}, outer=\mcs@d{geo/outer},
  top=\mcs@d{geo/body-top},
  textheight=\dimexpr\mcs@d{geo/body-bottom}-\mcs@d{geo/body-top}\relax,
  headheight=0pt, headsep=0pt, marginparwidth=0pt, marginparsep=0pt,
}
\setlength\topskip{\dimexpr\mcs@d{geo/first-baseline}-\mcs@d{geo/body-top}\relax}

\RequirePackage{mcs-pagedeco}
\RequirePackage{mcs-headings}
\RequirePackage{mcs-toc}
\RequirePackage{mcs-lists}
\RequirePackage{mcs-math-figures}
\RequirePackage{mcs-exercises}
\RequirePackage{mcs-boxes}
\RequirePackage{mcs-opener}
\RequirePackage{mcs-index}

\endinput
