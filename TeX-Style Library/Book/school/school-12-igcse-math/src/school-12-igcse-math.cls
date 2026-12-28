%% school-12-igcse-math.cls -- Milestone 1 (khung lop, options, thu tu nap). Khong chua thong so.
%%
%% GIA DINH (M1):
%%  A1. "pt" trong ho so dac ta la don vi PDF (1/72 in) = TeX `bp`.
%%  A2. ADR-05 = A (fallback neu thieu font ky hieu); ADR-26 = A (toan la chu van ban,
%%      KHONG nap unicode-math). Ca hai con cho nguoi dung duyet.
%%  A3. Duong dan font: dinh nghia \igcfontpath TRUOC \documentclass (mac dinh ./fonts/).
%%  A4. Kernel >= 2022-06 (dung \DeclareKeys/\ProcessKeyOptions), tuc TeX Live >= 2022.
\NeedsTeXFormat{LaTeX2e}[2022-06-01]
\ProvidesClass{school-12-igcse-math}[2026-11-27 v0.1 IGCSE mathematics coursebook (M1)]

\RequirePackage{iftex}
\ifluatex\else
  \ClassError{school-12-igcse-math}{LuaLaTeX is required}
    {Compile this document with lualatex.}%
  \expandafter\stop
\fi
\RequirePackage{etoolbox}
\RequirePackage{tsoptions}   % bảy tùy chọn chung; giá trị đầu là mặc định
\BookPackageOptions{mode={student}, output={print,screen}, theme={default},
  locale={en}, paper={auto}, fonts={licensed,free}, draft={false}}

% --- options (M1: khai bao; phan lon duoc dung o M2..M7) ---
\newcommand\igc@badoption[1]{%
  \ClassWarningNoLine{school-12-igcse-math}{Option `#1' ignored: sizes come from TYP tokens}}
\newcommand\igc@nosupport[1]{%
  \ClassError{school-12-igcse-math}{Option `#1' is not supported}
    {The design is two-sided.}}
\DeclareKeys[school-12-igcse-math]{
  proof        .if    = igc@proof,
  debuggrid    .if    = igc@debuggrid,
  lrhbold      .if    = igc@lrhbold,
  wecolumn     .if    = igc@wecolumn,
  chaptercolor .store = \igc@opt@chaptercolor,
  examtint     .store = \igc@opt@examtint,
  10pt         .code  = \igc@badoption{10pt},
  11pt         .code  = \igc@badoption{11pt},
  12pt         .code  = \igc@badoption{12pt},
  oneside      .code  = \igc@nosupport{oneside},
}
\providecommand\igc@opt@chaptercolor{}
\providecommand\igc@opt@examtint{}
\ProcessKeyOptions[school-12-igcse-math]
% fonts=licensed (mac dinh): phong ban quyen trong \igcfontpath
\BookIfPackageOptionTF{fonts}{free}{\input{igc-fonts-free.def}}{}

% --- lop co so (ADR-25): khong truyen tuy chon co chu ---
\PassOptionsToPackage{cmyk}{xcolor}
\LoadClass[twoside,openany]{book}

% Nhãn cố định: \igc@tx{<tên>}{<nhãn mặc định>}; \igc@text@<tên> nếu có thì in nhãn thay thế.
\newcommand\igc@tx[2]{\ifcsname igc@text@#1\endcsname\csname igc@text@#1\endcsname\else#2\fi}

% --- thu tu nap co dinh (II.2) ---
\RequirePackage{igc-tokens}
\RequirePackage{igc-colors}
\RequirePackage{igc-fonts}
\RequirePackage{igc-geometry}
\RequirePackage{igc-art}
\RequirePackage{igc-pagestyles}
\RequirePackage{igc-body}
\RequirePackage{igc-lists}
\RequirePackage{igc-sidenotes}
\RequirePackage{igc-counters}
\RequirePackage{igc-frontmatter}
\RequirePackage{igc-headings}
\RequirePackage{igc-boxes}
\RequirePackage{igc-figures}
\RequirePackage{igc-math}
\RequirePackage{igc-questions}
\RequirePackage{igc-boxes-we}
\RequirePackage{igc-endchapter}

% hyperref CUOI CUNG va chi khi output=screen (ADR-21); khong bookmark,
% khong khung quanh lien ket
\BookIfPackageOptionTF{output}{screen}{%
  \RequirePackage[bookmarks=false,pdfborder={0 0 0}]{hyperref}}{}

% ADR-15 (duyet, phuong an mac dinh): nen Exam luon la igcCOL33
\ifdefempty\igc@opt@examtint{}{%
  \ClassWarningNoLine{school-12-igcse-math}{Option `examtint' has no effect: ADR-15
    keeps igcCOL33 for every chapter}}

\endinput
