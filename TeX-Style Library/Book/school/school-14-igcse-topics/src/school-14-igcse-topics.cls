%% school-14-igcse-topics.cls -- entry point: options, engine check, load order.
%% No measurements and no colours live here (Token Contract, blueprint II.3).
%% The "10pt" passed to book is a class-option name, not a measurement.
\NeedsTeXFormat{LaTeX2e}[2023-06-01]
\ProvidesExplClass{school-14-igcse-topics}{2026-11-28}{1.0}{IGCSE-style mathematics textbook class}

\msg_new:nnn { school-14-igcse-topics } { need-luatex }
  { This~class~needs~LuaLaTeX~(ADR-03).~Compile~with~lualatex. }
\msg_new:nnn { school-14-igcse-topics } { no-oneside }
  { Option~'oneside'~is~not~supported:~mirrored~margins~are~mandatory~(GEO-02). }
\msg_new:nnn { school-14-igcse-topics } { unknown-option }
  { Unknown~class~option~'#1'. }
\msg_new:nnn { school-14-igcse-topics } { unknown-query }
  { Unknown~option~name~'#1'~in~\token_to_str:N \igm@option . }

%% Engine check first: nothing below is meant to run on another engine.
\sys_if_engine_luatex:F { \msg_fatal:nn { school-14-igcse-topics } { need-luatex } }

%% ---------------------------------------------------------------- options
\RequirePackage{tsoptions}   %% bảy tùy chọn chung; giá trị đầu là mặc định
\BookPackageOptions{mode={student}, output={screen,print}, theme={default},
  locale={en}, paper={auto}, fonts={free,licensed}, draft={false,true}}
\str_const:Ne \g__igm_opt_output_str { \BookPackageOption { output } }
\str_const:Ne \g__igm_opt_fonts_str { \BookPackageOption { fonts } }
\str_const:Ne \g__igm_opt_draft_str { \BookPackageOption { draft } }
\str_new:N \g__igm_opt_pagegroup_str
\str_new:N \g__igm_opt_links_str
\str_new:N \g__igm_opt_marginrule_str
\str_new:N \g__igm_opt_showframe_str
\str_if_eq:VnT \g__igm_opt_draft_str { true } { \PassOptionsToClass { draft } { book } }

\keys_define:nn { school-14-igcse-topics }
  {
    pagegroup .choices:nn = { none , cmyk }
      { \str_gset:NV \g__igm_opt_pagegroup_str \l_keys_choice_tl } ,
    pagegroup .initial:n = none ,
    links .choices:nn = { false , true }
      { \str_gset:NV \g__igm_opt_links_str \l_keys_choice_tl } ,
    links .initial:n = false ,
    links .default:n = true ,
    marginrule .choices:nn = { true , false }
      { \str_gset:NV \g__igm_opt_marginrule_str \l_keys_choice_tl } ,
    marginrule .initial:n = true ,
    showframe .choices:nn = { false , true }
      { \str_gset:NV \g__igm_opt_showframe_str \l_keys_choice_tl } ,
    showframe .initial:n = false ,
    showframe .default:n = true ,
    twoside .code:n = { } ,
    oneside .code:n = { \msg_fatal:nn { school-14-igcse-topics } { no-oneside } } ,
    unknown .code:n = { \msg_error:nnV { school-14-igcse-topics } { unknown-option } \l_keys_key_str } ,
  }
\ProcessKeyOptions [ school-14-igcse-topics ]

%% Public, expandable: \igm@option{output} -> screen | print, etc.
\cs_new:Npn \igm@option #1
  {
    \str_if_exist:cTF { g__igm_opt_ #1 _str }
      { \str_use:c { g__igm_opt_ #1 _str } }
      { \msg_expandable_error:nnn { school-14-igcse-topics } { unknown-query } {#1} }
  }

%% ---------------------------------------------------------------- load order (blueprint II.2)
\LoadClass [ 10pt , twoside , openany ] { book }          %% HR-03: no openright; lint-ok: option name
\RequirePackage { xcolor }                                %% before tokens and tikz
\RequirePackage { igm-tokens }                            %% single source of truth
\RequirePackage { amsmath }                               %% amsmath before unicode-math
\RequirePackage { mathtools }
\PassOptionsToPackage { no-math } { fontspec }
\RequirePackage { fontspec }
\RequirePackage { unicode-math }
\RequirePackage { graphicx }
\RequirePackage { tikz }                                  %% before tcolorbox
\RequirePackage { tcolorbox }
%% Library loaders read their files with the current catcodes: leave expl3 syntax first.
\ExplSyntaxOff
\usetikzlibrary{calc,shadings,fadings}
\tcbuselibrary{skins,breakable}
\ExplSyntaxOn
\RequirePackage { multicol }
\RequirePackage { enumitem }
\RequirePackage { tasks }
\RequirePackage { igm-fonts }
\RequirePackage { igm-draw }
\RequirePackage { igm-layout }
\RequirePackage { igm-furniture }
\RequirePackage { igm-coverage }
\RequirePackage { igm-text }
\RequirePackage { igm-math }
\RequirePackage { igm-chapter }
\RequirePackage { igm-investigation }
\RequirePackage { igm-exercise }
\RequirePackage { igm-tables }
\RequirePackage { igm-boxes }
\RequirePackage { igm-callout }
\RequirePackage { igm-figures }
\RequirePackage { igm-opener }
\RequirePackage { igm-toc }
\RequirePackage { igm-index }
\RequirePackage { igm-compat }

\str_if_eq:VnT \g__igm_opt_links_str { true }
  { \RequirePackage [ hidelinks ] { hyperref } }          %% always last
