% school-11-ib-physics.cls -- Giai doan 1-12: core, colors, fonts, geometry, pagestyle,
% spacing, headings, lists, margin, captions, boxes, math,
% tables, figures, plots, openers, toc, exam, refmatter, answers, compat
\NeedsTeXFormat{LaTeX2e}[2022-06-01]
\ProvidesClass{school-11-ib-physics}[2026-11-28 v1.0 IB Physics (phase 12)]

\RequirePackage{tsoptions}   % bảy tùy chọn chung; giá trị đầu là mặc định
\BookPackageOptions{mode={student}, output={screen}, theme={default},
  locale={en}, paper={auto}, fonts={free}, draft={false}}
% tuy chon cua IB chuyen sang ib-core; phan con lai sang book
\DeclareOption{compat-source}{\PassOptionsToPackage{compat-source}{ib-core}}
\DeclareOption{draftgrid}{\PassOptionsToPackage{draftgrid}{ib-core}}
\DeclareOption*{%
  \expandafter\ib@splitopt\CurrentOption=\@nil}
\def\ib@splitopt#1=#2\@nil{%
  \def\ib@key{#1}\def\ib@rest{#2}%
  \ifx\ib@rest\@empty
    \PassOptionsToClass{\CurrentOption}{book}%
  \else
    \PassOptionsToPackage{\CurrentOption}{ib-core}%
  \fi}
\ProcessOptions\relax

% openany: GR-13
\PassOptionsToPackage{fleqn}{amsmath}
\LoadClass[twoside,openany]{book}

% Nhãn cố định: \ib@tx{<tên>}{<nhãn mặc định>}; \ib@text@<tên> nếu có thì in nhãn thay thế.
\newcommand\ib@tx[2]{\ifcsname ib@text@#1\endcsname\csname ib@text@#1\endcsname\else#2\fi}
\RequirePackage{ib-core}
\RequirePackage{ib-colors}
\RequirePackage{ib-geometry}
\RequirePackage{ib-fonts}
\RequirePackage{ib-pagestyle}
\RequirePackage{ib-spacing}
\RequirePackage{ib-headings}
\RequirePackage{ib-lists}
\RequirePackage{ib-margin}
\RequirePackage{ib-captions}
\RequirePackage{ib-boxes}
\RequirePackage{ib-math}
\RequirePackage{ib-tables}
\RequirePackage{ib-figures}
\RequirePackage{ib-plots}
\RequirePackage{ib-openers}
\RequirePackage{ib-toc}
\RequirePackage{ib-exam}
\RequirePackage{ib-refmatter}
\RequirePackage{ib-answers}
\RequirePackage{ib-compat}

\pagestyle{ibmain}
\AtBeginDocument{\normalfont\normalsize\ib@ragged}
\endinput
