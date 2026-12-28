% school-10-alevel-pure.cls -- lớp sách A Level Pure Mathematics 1 (Milestone M1).
% Trách nhiệm: option, \PassOptionsToPackage, thứ tự nạp II.2.a.
% KHÔNG định nghĩa token, kích thước hay hộp ở đây.
\NeedsTeXFormat{LaTeX2e}[2022/06/01]
\ProvidesClass{school-10-alevel-pure}[2026/11/27 v0.1 A Level Pure Mathematics 1]

% --- Kiểm engine (APM-E00) ---------------------------------------------------
\ifx\directlua\@undefined
  \ClassError{school-10-alevel-pure}{[APM-E00] LuaLaTeX is required}
    {Compile with lualatex.}%
  \expandafter\stop
\fi

% output=auto: có tràn lề, chưa dùng dấu in; screen: đúng khổ trim; print: có tràn lề và chế độ in
\RequirePackage{tsoptions}   % bảy tùy chọn chung; giá trị đầu là mặc định
\BookPackageOptions{mode={student}, output={auto,screen,print}, theme={default},
  locale={en}, paper={auto}, fonts={free,licensed}, draft={false,true}}
\RequirePackage{iftex}
% Module trong sty/ và lua/ được tìm qua TEXINPUTS/LUAINPUTS (xem .latexmkrc).

% --- Option (II.3.d) -----------------------------------------------------------
\newif\ifapm@bleed      \apm@bleedtrue
\newif\ifapm@print
\newif\ifapm@proof
\newif\ifapm@draft
\newif\ifapm@debuggrid
\newif\ifapm@answers
\edef\apm@fontset{\BookPackageOption{fonts}}
\BookIfPackageOptionTF{output}{screen}{\apm@bleedfalse}{}
\BookIfPackageOptionTF{output}{print}{\apm@printtrue}{}
\BookIfPackageOptionTF{draft}{true}{\apm@drafttrue}{}

\ExplSyntaxOn
\keys_define:nn { apm/class }
  {
    proof     .code:n = { \use:c { apm@prooftrue } } ,
    debuggrid .code:n = { \use:c { apm@debuggridtrue } } ,
    answers   .code:n = { \use:c { apm@answerstrue } } ,
    unknown   .code:n =
      { \msg_warning:nnx { school-10-alevel-pure } { unknown-option } { \l_keys_key_str } } ,
  }
\msg_new:nnn { school-10-alevel-pure } { unknown-option }
  { [APM-W04]~Unknown~class~option~'#1'~ignored. }
\ProcessKeyOptions [ apm/class ]

\ExplSyntaxOff
% proof = chỉ trim (ADR-02), dùng để so pixel.
\ifapm@proof \apm@bleedfalse \fi

% Option của lớp không được rò sang gói (vd. 'draft' sẽ tắt liên kết và ảnh).
\let\@classoptionslist\@empty
\ifdefined\@raw@classoptionslist \let\@raw@classoptionslist\@empty \fi

% --- Option truyền trước (II.2.a) -----------------------------------------------
% Khác II.2.a: xcolor bỏ 'hyperref' (đã lỗi thời, sinh cảnh báo); microtype
% 'kerning=false' vì kerning=true chỉ chạy với pdfTeX (lỗi trên LuaTeX).
\PassOptionsToPackage{table}{xcolor}
\PassOptionsToPackage{fleqn}{amsmath}
\PassOptionsToPackage{warnings-off={mathtools-colon,mathtools-overbracket}}{unicode-math}
\PassOptionsToPackage{protrusion=false,expansion=false,tracking=false,kerning=false,spacing=false}{microtype}
\PassOptionsToPackage{explicit}{titlesec}
\PassOptionsToPackage{hidelinks,pdfusetitle,bookmarksnumbered,unicode}{hyperref}

% --- 0 ---
\LoadClass[twoside,openany,10pt]{book}
% --- 1-2 ---
\RequirePackage{xcolor}
\RequirePackage{apm-tokens}
% --- 3 ---
\RequirePackage{amsmath}
\RequirePackage{mathtools}
% --- 4-5 ---
\RequirePackage{fontspec}
\RequirePackage{unicode-math}
\RequirePackage{luaotfload}
\RequirePackage[british]{babel} % GR-1; ngắt từ tắt ở apm-text (GR-14)
\RequirePackage{apm-fonts}
% --- 6-7 ---
\RequirePackage{tikz}
\usetikzlibrary{calc,positioning,arrows.meta,decorations.pathmorphing}
\RequirePackage{eso-pic}
\RequirePackage{apm-page}
% --- 8-9 ---
\RequirePackage{enumitem}
\RequirePackage{microtype}
\RequirePackage{apm-text}
% --- 10-13 ---
\RequirePackage{titlesec}
\RequirePackage{apm-headings}
\RequirePackage{apm-math}
\RequirePackage{apm-figures}
% --- 14-17 ---
\RequirePackage[skins]{tcolorbox}
\RequirePackage{tabularray}
\RequirePackage{multicol}
\RequirePackage{marginnote}
\RequirePackage{apm-boxes}
\RequirePackage{apm-exercises}
\RequirePackage{apm-checklist}
% --- 18-19 ---
\RequirePackage{titletoc}
\RequirePackage{apm-toc}
\RequirePackage{apm-backmatter}
% --- 20: hyperref/bookmark cuối cùng ---
\RequirePackage{hyperref}
\RequirePackage{bookmark}
% --- 21 ---
\RequirePackage{apm-compat}

\ifapm@answers
  \apm@warn{W01}{Option 'answers' is reserved (WL-27) and has no effect}
\fi
\endinput
