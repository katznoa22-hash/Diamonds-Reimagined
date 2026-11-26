%% diamonds.cls: "Ivory Elegance" document class for Diamonds Reimagined
%% Team noavital, Assignment 02. Compile with XeLaTeX + Biber.
%%
%% Class options:
%%   screen (default)  ivory page background
%%   print             white background, for printing
%%   draft             passed to the report class (shows overfull boxes)
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{diamonds}[2026/11/26 v0.1 Ivory Elegance report class]

% ---------- Options ----------
\newif\if@ivoryscreen \@ivoryscreentrue
\DeclareOption{print}{\@ivoryscreenfalse}
\DeclareOption{screen}{\@ivoryscreentrue}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{report}}
\ProcessOptions\relax
\LoadClass[11pt,a4paper,oneside]{report}

% ---------- Engine check ----------
\RequirePackage{iftex}
\RequireXeTeX

% ---------- Core packages ----------
\RequirePackage[margin=2.6cm,top=3cm,bottom=3cm,headheight=14pt]{geometry}
\RequirePackage{fontspec}
\RequirePackage[dvipsnames]{xcolor}
\RequirePackage{graphicx}
\RequirePackage{booktabs}
\RequirePackage{caption}
\RequirePackage{titlesec}
\RequirePackage{fancyhdr}
\RequirePackage{enumitem}
\RequirePackage{microtype}
\RequirePackage{csquotes}
\RequirePackage[backend=biber,style=authoryear,maxcitenames=2]{biblatex}
\RequirePackage{hyperref}

\graphicspath{{figures/}{graphs/}}

% ---------- Palette: Ivory Elegance ----------
\definecolor{ivory}{HTML}{FBF8F0}      % page
\definecolor{ink}{HTML}{2B2A28}        % body text
\definecolor{champagne}{HTML}{B08D57}  % accent (headings, rules)
\definecolor{taupe}{HTML}{8A8178}      % secondary text
\definecolor{pearl}{HTML}{EDE7DA}      % boxes, table rules

\if@ivoryscreen \pagecolor{ivory} \fi
\color{ink}

% ---------- Fonts ----------
% TeX Gyre (shipped with MiKTeX) loaded by file name; Windows fonts as fallback.
\IfFileExists{texgyrepagella-regular.otf}
  {\setmainfont{texgyrepagella}[Extension=.otf,UprightFont=*-regular,
     BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]}
  {\setmainfont{Georgia}}
\IfFileExists{texgyreheros-regular.otf}
  {\setsansfont{texgyreheros}[Extension=.otf,UprightFont=*-regular,
     BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]}
  {\setsansfont{Calibri}}
\IfFileExists{texgyrecursor-regular.otf}
  {\setmonofont{texgyrecursor}[Extension=.otf,UprightFont=*-regular,
     BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]}
  {\setmonofont{Consolas}}

% ---------- Headings ----------
\titleformat{\chapter}[display]
  {\normalfont\sffamily\color{ink}}
  {\color{champagne}\large\scshape Chapter \thechapter}
  {6pt}
  {\Huge\rmfamily}
  [\vspace{4pt}{\color{champagne}\titlerule[0.6pt]}]
\titlespacing*{\chapter}{0pt}{20pt}{28pt}
\titleformat{\section}
  {\normalfont\Large\rmfamily\color{ink}}{\color{champagne}\thesection}{0.8em}{}
\titleformat{\subsection}
  {\normalfont\large\sffamily\color{taupe}}{\thesubsection}{0.8em}{}

% ---------- Header / footer ----------
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\sffamily\color{taupe}\scshape Diamonds Reimagined}
\fancyhead[R]{\small\sffamily\color{taupe}\nouppercase{\leftmark}}
\fancyfoot[C]{\small\sffamily\color{champagne}\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\headrule}{{\color{pearl}\hrule height\headrulewidth width\headwidth}}
\fancypagestyle{plain}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}%
  \fancyfoot[C]{\small\sffamily\color{champagne}\thepage}}

% ---------- Captions, lists, links ----------
\captionsetup{font={small,sf},labelfont={color=champagne,bf},labelsep=period}
\setlist{itemsep=2pt,topsep=4pt}
\hypersetup{colorlinks=true,linkcolor=champagne!80!black,
  citecolor=champagne!80!black,urlcolor=taupe}

% ---------- Metadata ----------
\newcommand{\@subtitle}{}
\newcommand{\subtitle}[1]{\renewcommand{\@subtitle}{#1}}
\newcommand{\@course}{}
\newcommand{\course}[1]{\renewcommand{\@course}{#1}}
\newcommand{\@team}{}
\newcommand{\team}[1]{\renewcommand{\@team}{#1}}

% ---------- Title page ----------
\renewcommand{\maketitle}{%
  \begin{titlepage}
    \if@ivoryscreen \pagecolor{ivory} \fi
    \centering
    \vspace*{0.22\textheight}
    {\color{champagne}\rule{0.35\textwidth}{0.6pt}\par}
    \vspace{18pt}
    {\fontsize{34}{40}\selectfont\color{ink}\@title\par}
    \vspace{10pt}
    {\Large\sffamily\color{taupe}\@subtitle\par}
    \vspace{18pt}
    {\color{champagne}\rule{0.35\textwidth}{0.6pt}\par}
    \vfill
    {\large\def\and{\unskip\enspace{\color{champagne}\textperiodcentered}\enspace}\@author\par}
    \vspace{6pt}
    {\sffamily\color{taupe}\@team\par}
    {\sffamily\color{taupe}\@course\par}
    \vspace{6pt}
    {\sffamily\color{taupe}\@date\par}
  \end{titlepage}}

% ---------- Placeholders ----------
% \todo{...} prints a visible marker. A final build must contain none
% (tests/test_structure.py can enforce this with FINAL=1).
\newcommand{\todo}[1]{%
  \par\noindent\fcolorbox{champagne}{pearl}{%
    \parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule}{%
      \small\sffamily\color{taupe}\textbf{To do:} #1}}\par}

\endinput
