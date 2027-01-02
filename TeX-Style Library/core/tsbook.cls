%% tsbook.cls -- một văn bản Book*, đổi style bằng khóa style=<id> (plan-015, mục 3 và 4)
\NeedsTeXFormat{LaTeX2e}[2023-11-01]
\ProvidesClass{tsbook}[2026/12/26 v2.0 Lop chung cho cac goi style]
\RequirePackage{tsengine}
\RequirePackage{tsbook-keys}
\RequirePackage{tsbook-locale}
\RequirePackage{tsbook-semantics}
\RequirePackage{tsbook-exercises}
\RequirePackage{tsbook-components}
\RequirePackage{tsbook-enrich}
\RequirePackage{tsbook-fallback}
\ExplSyntaxOn
\msg_new:nnn { tsbook } { style-missing }
  { Khong~tim~thay~style~'#1':~can~tep~tsstyle-#1.def~trong~TEXINPUTS. }
\msg_new:nnn { tsbook } { option-foreign }
  { Tuy~chon~'#1'~khong~phai~cua~tsbook,~chuyen~cho~lop~nen~va~goi~style.~Tuy~chon~cua~tsbook:~#2. }

% Tách khóa của tsbook khỏi danh sách tùy chọn chung: nhiều gói style tự đọc danh sách đó,
% và có gói dùng khóa trùng tên với nghĩa khác.
\tl_new:N \l__tsbook_own_tl
\tl_new:N \l__tsbook_rest_tl
\cs_new_protected:Npn \__tsbook_split_flag:n #1
  {
    \tl_if_exist:cTF { g__tsbook_option_ \tl_to_str:n {#1} _tl }
      { \tl_put_right:Nn \l__tsbook_own_tl { #1 , } }
      { \tl_put_right:Nn \l__tsbook_rest_tl { #1 , } }
  }
\cs_new_protected:Npn \__tsbook_split_pair:nn #1#2
  {
    \tl_if_exist:cTF { g__tsbook_option_ \tl_to_str:n {#1} _tl }
      {
        \str_if_eq:nnTF {#1} { style }
          { \tl_gset:Nn \g__tsbook_option_style_tl {#2} }
          { \tl_put_right:Nn \l__tsbook_own_tl { #1 = {#2} , } }
      }
      {
        \msg_warning:nnee { tsbook } { option-foreign } { \tl_to_str:n {#1} }
          { \seq_use:Nn \g__tsbook_options_seq { ,~ } }
        \tl_put_right:Nn \l__tsbook_rest_tl { #1 = {#2} , }
      }
  }
\cs_new_protected:Npn \tsbook@split
  {
    \exp_args:NNNV \keyval_parse:NNn \__tsbook_split_flag:n \__tsbook_split_pair:nn \@raw@classoptionslist
    \tl_gset_eq:NN \@raw@classoptionslist \l__tsbook_rest_tl
    \tl_gset_eq:NN \@classoptionslist \l__tsbook_rest_tl
  }

% Style: \BookDeclareStyle{<id>}{class=, class-options=, package=, package-options=, adapter=, defaults=, foreign=, forward=}
% forward: tùy chọn chung chuyển nguyên tên cho gói (không có gói thì cho lớp); gói tự đổi sang tên gốc.
% foreign=drop: lớp nền coi tùy chọn lạ là lỗi, nên không chuyển tùy chọn ngoài hợp đồng cho nó.
\clist_map_inline:nn { foreign , class , class-options , package , package-options , adapter , defaults , forward }
  {
    \tl_new:c { g__tsbook_style_#1_tl }
    \keys_define:nn { tsbook/style } { #1 .tl_gset:c = { g__tsbook_style_#1_tl } }
  }
\NewDocumentCommand \BookDeclareStyle { m m }
  { \keys_set:nn { tsbook/style } {#2} }
\NewExpandableDocumentCommand \BookPaper { }
  { \str_if_eq:eeF { \BookOption {paper} } { auto } { \BookOption {paper} paper } }

\cs_new_protected:Npn \tsbook@readstyle
  {
    \file_if_exist_input:nF { tsstyle- \g__tsbook_option_style_tl .def }
      { \msg_fatal:nne { tsbook } { style-missing } { \g__tsbook_option_style_tl } }
  }
\cs_new_protected:Npn \tsbook@applyoptions
  {
    \keys_set:nv { tsbook/options } { g__tsbook_style_defaults_tl }
    \keys_set:nV { tsbook/options } \l__tsbook_own_tl
  }
\cs_new:Npn \__tsbook_forward_item:n #1 { , #1 = \BookOption {#1} }
\cs_new:Npn \__tsbook_forward: { \clist_map_function:NN \g__tsbook_style_forward_tl \__tsbook_forward_item:n }
\cs_new_protected:Npn \tsbook@loadclass
  {
    \use:e
      {
        \exp_not:N \LoadClass
          [
            \tl_use:c { g__tsbook_style_class-options_tl }
            \tl_if_empty:NT \g__tsbook_style_package_tl { \__tsbook_forward: }
            \str_if_eq:VnF \g__tsbook_style_foreign_tl { drop } { , \exp_not:V \l__tsbook_rest_tl }
          ]
          { \g__tsbook_style_class_tl }
      }
  }
\cs_new_protected:Npn \tsbook@loadpackage
  {
    \tl_if_empty:NF \g__tsbook_style_package_tl
      {
        \use:e
          {
            \exp_not:N \RequirePackage
              [ \tl_use:c { g__tsbook_style_package-options_tl } \__tsbook_forward: ] { \g__tsbook_style_package_tl }
          }
      }
  }
\cs_new_protected:Npn \tsbook@loadadapter
  {
    \tl_if_empty:NF \g__tsbook_style_adapter_tl
      { \exp_args:NV \RequirePackage \g__tsbook_style_adapter_tl }
  }
% Gói tính toán (TeX-Compute) nạp sau: chọn theme hình cùng tên với style. \TCTheme của người viết vẫn được ưu tiên.
\cs_new_protected:Npn \__tsbook_compute_theme:n #1
  { \file_if_exist:nT { tctheme-#1.code.tex } { \TCTheme { name = #1 } } }
\cs_generate_variant:Nn \__tsbook_compute_theme:n { V }
\cs_new_protected:Npn \tsbook@finish
  {
    \bool_gset_true:N \g__tsbook_loaded_bool
    \AddToHook { package/tccore/after } { \__tsbook_compute_theme:V \g__tsbook_option_style_tl }
  }
\ExplSyntaxOff
% Gọi ngoài vùng cú pháp expl3 để tệp của gói được đọc với mã ký tự thường.
\tsbook@split
\tsbook@readstyle
\tsbook@applyoptions
\tsbook@loadclass
\tsbook@loadpackage
\RequirePackage{xcolor}% sau gói style, để gói tự chọn tùy chọn của xcolor
\RequirePackage{tabularx}% cho \BookTabular
\RequirePackage{multicol}% cho chỉ mục
\RequirePackage{graphicx}% cho chân dung ở BookBiography
\providecolor{tsbook-primary}{HTML}{1F4E79}
\providecolor{tsbook-muted}{HTML}{5F6B76}
\tsbook@loadadapter
\tsbook@finish
\endinput
