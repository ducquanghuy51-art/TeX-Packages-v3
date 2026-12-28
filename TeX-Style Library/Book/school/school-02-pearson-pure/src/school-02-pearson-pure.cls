\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{school-02-pearson-pure}[2026/11/05 Pearson Edexcel CP1 Document Class]

% Keep book's 10pt foundation; the package owns the exact size ladder.
\DeclareOption{10pt}{\PassOptionsToPackage{fontsize=10}{school-02-pearson-pure}}
\DeclareOption{10.5pt}{\PassOptionsToPackage{fontsize=10.5}{school-02-pearson-pure}}
\DeclareOption{11pt}{\PassOptionsToPackage{fontsize=11}{school-02-pearson-pure}}
\DeclareOption{12pt}{\PassOptionsToPackage{fontsize=12}{school-02-pearson-pure}}
\DeclareOption*{\PassOptionsToPackage{\CurrentOption}{school-02-pearson-pure}}
\ProcessOptions*\relax

\LoadClass[10pt,twoside,openany]{book}
\RequirePackage{school-02-pearson-pure}

\endinput
