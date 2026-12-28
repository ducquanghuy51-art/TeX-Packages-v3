%% university-09-calculus.cls -- Calculus: Early Transcendentals 10e (reproduction class)
%% Milestone M1: class frame, options, tokens, fonts.  Engine: LuaLaTeX (XeLaTeX compatible).
\NeedsTeXFormat{LaTeX2e}[2022-11-01]
\ProvidesClass{university-09-calculus}[2026/11/26 v0.1.0 calcet class (M1)]

\RequirePackage{etoolbox}
\RequirePackage{iftex}
\ifLuaTeX\else\ifXeTeX\else
  \ClassError{university-09-calculus}{LuaLaTeX or XeLaTeX is required}{Compile with lualatex (preferred) or xelatex.}
\fi\fi

\RequirePackage{tsoptions}   % bảy tùy chọn chung; giá trị đầu là mặc định
\BookPackageOptions{mode={teacher,student}, output={print,screen}, theme={default},
  locale={en,vi}, paper={auto}, fonts={free,licensed}, draft={false,true}}
%% ---- option store (defaults) ----
\edef\calcet@opt@output{\BookPackageOption{output}}
\edef\calcet@opt@draft{\BookIfPackageOptionTF{draft}{true}{on}{off}}
\def\calcet@opt@side{two}     % one | two
\edef\calcet@opt@solutions{\BookIfPackageOptionTF{mode}{teacher}{on}{off}}
\edef\calcet@opt@fonts{\BookPackageOption{fonts}}
\def\calcet@opt@math{termes}  % termes | stix
\edef\calcet@opt@lang{\BookIfPackageOptionTF{locale}{vi}{vietnamese}{english}} % babel name
\def\calcet@opt@grid{off}
\def\calcet@opt@trim{none}    % none | crop
\def\calcet@opt@exset{flow}   % flow | newpage

\DeclareOption{oneside}{\def\calcet@opt@side{one}}
\DeclareOption{twoside}{\def\calcet@opt@side{two}}
\DeclareOption{math=termes}{\def\calcet@opt@math{termes}}
\DeclareOption{math=stix}{\def\calcet@opt@math{stix}}
\DeclareOption{grid=on}{\def\calcet@opt@grid{on}}
\DeclareOption{grid=off}{\def\calcet@opt@grid{off}}
\DeclareOption{trim=none}{\def\calcet@opt@trim{none}}
\DeclareOption{trim=crop}{\def\calcet@opt@trim{crop}}
\DeclareOption{exset=flow}{\def\calcet@opt@exset{flow}}
\DeclareOption{exset=newpage}{\def\calcet@opt@exset{newpage}}
\DeclareOption*{\ClassWarning{university-09-calculus}{Unknown option `\CurrentOption' ignored}}
\ProcessOptions\relax

%% ---- option clashes: pass BEFORE any package is loaded (ADR-22, II.2) ----
\ifdefstring\calcet@opt@output{screen}{%
  \PassOptionsToPackage{table,rgb}{xcolor}%
  \PassOptionsToPackage{colorlinks,linkcolor=calcet-blue,urlcolor=calcet-blue,citecolor=calcet-blue}{hyperref}%
}{%
  \PassOptionsToPackage{table,cmyk}{xcolor}%
  \PassOptionsToPackage{hidelinks}{hyperref}%
}

%% ---- base class (GR-03: two-sided, new chapters on odd pages) ----
\ifdefstring\calcet@opt@side{one}{%
  \LoadClass[10pt,oneside,openright]{book}%
}{%
  \LoadClass[10pt,twoside,openright]{book}%
}

%% ---- layered modules, in II.2 order ----
\RequirePackage{calcet-tokens}   % L0  SSOT: colours, sizes, typography specs
\RequirePackage{calcet-fonts}    % L0  font families, TYP-* switches, math font
\RequirePackage{calcet-layout}   % L1  geometry, parity, paragraph shape (M2)
\RequirePackage{calcet-primitives}% L1  layer queue, rules, squares, triangles (M2)
\RequirePackage{calcet-pagestyles}% L1  CMP-02/03/24 (M2)
\RequirePackage{calcet-hierarchy}% L2  sections, sub-sections, run-in, bullets (M3)
\RequirePackage{calcet-opener}   % L2  chapter / front-matter openers (M3)
\RequirePackage{calcet-frontmatter}% L2 reviewers, wide paragraphs (M3)
\RequirePackage{calcet-icons}    % L2  STR-06 icons (M4)
\RequirePackage{calcet-toc}      % L2  table of contents (M4)
\RequirePackage{calcet-counters}% L2  counters (M5)
\RequirePackage{calcet-boxes}    % L2  boxes (M5)
\RequirePackage{calcet-math}     % L2  display math (M6)
\RequirePackage{calcet-floats}   % L2  tables / figures (M6)
\RequirePackage{calcet-graphics} % L2  TikZ styles, graphpanel (M6)
\RequirePackage{calcet-exercises} % L3  exercise blocks (M7)
\RequirePackage{calcet-helpers}  % L5  small public API (skeleton in M1)
\RequirePackage{calcet-compat}   % L5  hyperref/bookmark/cleveref (loaded last)

\ClassInfo{university-09-calculus}{output=\calcet@opt@output, side=\calcet@opt@side, fonts=\calcet@opt@fonts,
  math=\calcet@opt@math, lang=\calcet@opt@lang}
\endinput
