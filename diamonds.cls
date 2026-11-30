%% diamonds.cls: "Ivory Elegance" document class for Diamonds Reimagined
%% Team noavital, Assignment 02.
%% Official engine: LuaLaTeX (MiKTeX) + Biber (scripts/build.ps1). XeLaTeX is
%% still accepted, with a warning.
%%
%% Class options:
%%   screen (default)  ivory page background
%%   print             white background, for printing
%%   draft             passed to the report class (shows overfull boxes)
%%   final             release build: \todo and pending \needsource markers are errors (v0.5)
%%
%% Version history: docs/cls-changelog.md (checked by the qa-cls-version skill).
\NeedsTeXFormat{LaTeX2e}
\def\DiamondsClassDate{2026/11/30}
\def\DiamondsClassVersion{0.6.3}
\ProvidesClass{diamonds}[2026/11/30 v0.6.3 Ivory Elegance report class]
\typeout{diamonds.cls: Ivory Elegance v\DiamondsClassVersion\space(\DiamondsClassDate)}

% ---------- Options ----------
\newif\if@ivoryscreen \@ivoryscreentrue
\newif\if@ivoryfinal \@ivoryfinalfalse
\DeclareOption{final}{\@ivoryfinaltrue\PassOptionsToClass{final}{report}}
\DeclareOption{print}{\@ivoryscreenfalse}
\DeclareOption{screen}{\@ivoryscreentrue}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{report}}
\ProcessOptions\relax
\LoadClass[11pt,a4paper,oneside]{report}

% ---------- Engine check ----------
% Unicode engine required (LuaTeX official, XeTeX tolerated during migration).
\RequirePackage{iftex}
\RequireTUTeX
\ifluatex
  \typeout{diamonds.cls: engine = LuaTeX (official)}
\else
  \ClassWarningNoLine{diamonds}{Compiled with XeTeX. The official engine is LuaLaTeX}
\fi

% ---------- Core packages ----------
% Text block (v0.5, VQ6): 13 cm at 11 pt Pagella gives about 75-80 characters
% per line (target 60-80); the vertical margins are reduced to keep the page count.
\RequirePackage[a4paper,textwidth=13cm,hcentering,top=2.5cm,bottom=2.7cm,headheight=14pt]{geometry}
\RequirePackage{fontspec}
\RequirePackage[dvipsnames,table]{xcolor}
\RequirePackage{amsmath}   % before cleveref and unicode-math (load-order requirements)
\RequirePackage{graphicx}
\RequirePackage{booktabs}
\RequirePackage{caption}
\RequirePackage{titlesec}
\RequirePackage{fancyhdr}
\RequirePackage{enumitem}
\RequirePackage{microtype}
\RequirePackage{csquotes}
% IEEE reference style (official requirement): numeric [1], sorted by citation order.
\RequirePackage[backend=biber,style=ieee,sorting=none]{biblatex}
% Print the bibliography only when something was cited. With zero citations,
% Biber writes an empty .bbl and \printbibliography leaves a permanent false
% "undefined references" / "Please (re)run Biber" state. A citation in this
% run, or one recorded in the .aux by the previous run, keeps normal behaviour
% (including genuine rerun warnings).
\newif\if@diamonds@cited
\newif\if@diamonds@citedprev
\AtEveryCitekey{\global\@diamonds@citedtrue}
\AtBeginDocument{%
  \NewCommandCopy\diamonds@nocite\nocite
  \protected\def\nocite{\global\@diamonds@citedtrue\diamonds@nocite}}
\AtEndDocument{\if@diamonds@cited
  \immediate\write\@mainaux{\string\global\string\@diamonds@citedprevtrue}\fi}
\NewCommandCopy\diamonds@printbibliography\printbibliography
\RenewDocumentCommand\printbibliography{O{}}{%
  \ifnum0\if@diamonds@cited1\fi\if@diamonds@citedprev1\fi>0
    \diamonds@printbibliography[#1]%
  \else
    \ClassWarningNoLine{diamonds}{No citations: bibliography omitted}%
  \fi}
\RequirePackage{hyperref}
\RequirePackage[capitalize,noabbrev]{cleveref}   % \cref{...} -> "Chapter 2", "Table 3" (after hyperref)
\RequirePackage{url}     % already loaded by hyperref; needed for \DeclareUrlCommand
\RequirePackage{array}   % already loaded by colortbl (xcolor[table]); needed for \newcolumntype

\graphicspath{{figures/}{graphs/}}

% Line breaking: a modest emergency stretch lets TeX resolve tight paragraphs with
% slightly looser spacing instead of an overfull line.
\setlength{\emergencystretch}{1.5em}

% ---------- Palette: Ivory Elegance ----------
\definecolor{ivory}{HTML}{FBF8F0}      % page
\definecolor{ink}{HTML}{2B2A28}        % body text
% v0.5 (VQ2): every text colour reaches at least 4.5:1 against ivory, white and
% pearl boxes (WCAG 2.x). The light champagne is kept for rules and borders only.
\definecolor{champagne}{HTML}{B08D57}  % decorative accent: rules, borders (not text)
\definecolor{champagnetext}{HTML}{7D6235} % accent text: 5.39:1 on ivory, 4.64:1 on pearl
\definecolor{taupe}{HTML}{6B635B}      % secondary text: 5.56:1 on ivory, 4.79:1 on pearl
\definecolor{pearl}{HTML}{EDE7DA}      % boxes, table rules

\if@ivoryscreen \pagecolor{ivory} \fi
\color{ink}
% Plain table rows match the page: ivory on screen, white in print.
\if@ivoryscreen \colorlet{tablebase}{ivory} \else \colorlet{tablebase}{white} \fi

% ---------- Fonts ----------
% TeX Gyre (shipped with MiKTeX) loaded by file name; Windows fonts as fallback.
% \IfFontExistsTF searches font paths (fonts/opentype/...), unlike \IfFileExists,
% which only searches TeX input paths and therefore always took the fallback.
\IfFontExistsTF{texgyrepagella-regular.otf}
  {\setmainfont{texgyrepagella}[Extension=.otf,UprightFont=*-regular,
     BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]}
  {\ClassWarningNoLine{diamonds}{TeX Gyre Pagella not found; falling back to Georgia}%
   \setmainfont{Georgia}}
\IfFontExistsTF{texgyreheros-regular.otf}
  {\setsansfont{texgyreheros}[Extension=.otf,UprightFont=*-regular,
     BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]}
  {\ClassWarningNoLine{diamonds}{TeX Gyre Heros not found; falling back to Calibri}%
   \setsansfont{Calibri}}
\IfFontExistsTF{texgyrecursor-regular.otf}
  {\setmonofont{texgyrecursor}[Extension=.otf,UprightFont=*-regular,
     BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]}
  {\ClassWarningNoLine{diamonds}{TeX Gyre Cursor not found; falling back to Consolas}%
   \setmonofont{Consolas}}
% Math: TeX Gyre Pagella Math via unicode-math; Computer Modern as fallback.
% (amsmath is loaded with the core packages, before cleveref and unicode-math.)
\IfFontExistsTF{texgyrepagella-math.otf}
  {\RequirePackage{unicode-math}%
   \setmathfont{texgyrepagella-math.otf}}
  {\ClassWarningNoLine{diamonds}{TeX Gyre Pagella Math not found; math uses Computer Modern}}

% ---------- Headings ----------
\titleformat{\chapter}[display]
  {\normalfont\sffamily\color{ink}}
  {\color{champagnetext}\large\scshape Chapter \thechapter}
  {6pt}
  {\Huge\rmfamily\raggedright\hyphenpenalty=10000\exhyphenpenalty=10000}% v0.6.1: break titles between words
  [\vspace{4pt}{\color{champagne}\titlerule[0.6pt]}]
\titlespacing*{\chapter}{0pt}{0pt}{18pt}
\titleformat{\section}
  {\normalfont\Large\rmfamily\color{ink}}{\color{champagnetext}\thesection}{0.8em}{}
\titlespacing*{\section}{0pt}{2.6ex plus 0.6ex minus 0.3ex}{1.2ex plus 0.2ex}
\titleformat{\subsection}
  {\normalfont\large\sffamily\color{taupe}}{\thesubsection}{0.8em}{}
\titlespacing*{\subsection}{0pt}{2ex plus 0.5ex minus 0.2ex}{0.8ex plus 0.2ex}

% ---------- Header / footer ----------
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\sffamily\color{taupe}\scshape Diamonds Reimagined}
\fancyhead[R]{\small\sffamily\color{taupe}\nouppercase{\leftmark}}
\fancyfoot[C]{\small\sffamily\color{champagnetext}\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\headrule}{{\color{pearl}\hrule height\headrulewidth width\headwidth}}
\fancypagestyle{plain}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}%
  \fancyfoot[C]{\small\sffamily\color{champagnetext}\thepage}}

% ---------- Captions, lists, links ----------
\captionsetup{font={small,sf},labelfont={color=champagnetext,bf},labelsep=period}
\setlist{itemsep=2pt,topsep=4pt}
\hypersetup{colorlinks=true,linkcolor=champagnetext,
  citecolor=champagnetext,urlcolor=taupe}
% v0.6.3: anchors (including page anchors) are named from hyperref's own unique counters, not
% from \thepage, so the title page and arabic page 1 no longer both create "page.1" when a
% document switches from roman to arabic numbering. Cross-references are unaffected.
\hypersetup{hypertexnames=false}

% ---------- Reproducible PDF output (v0.6.2) ----------
% Rebuilding the same sources must give a byte-identical PDF (lecturer requirement: re-running
% lualatex yields the same PDF). LuaTeX otherwise embeds the build time (/CreationDate, /ModDate)
% and a trailer /ID derived from the build path. Omit the two dates and set a constant ID.
\pdfvariable suppressoptionalinfo \numexpr 32 + 64\relax
\pdfvariable trailerid {[<1332BA5C2B6EEE3219F0D377A38A5E1F> <1332BA5C2B6EEE3219F0D377A38A5E1F>]}% MD5 of the project name; no Lua

% ---------- Metadata ----------
\newcommand{\@subtitle}{}
\newcommand{\subtitle}[1]{\renewcommand{\@subtitle}{#1}}
\newcommand{\@course}{}
\newcommand{\course}[1]{\renewcommand{\@course}{#1}}
\newcommand{\@team}{}
\newcommand{\team}[1]{\renewcommand{\@team}{#1}}
% Optional cover emblem (v0.6): \coverimage{<file in figures/ or graphs/>}; empty = none
\newcommand{\@coverimage}{}
\newcommand{\coverimage}[1]{\renewcommand{\@coverimage}{#1}}
\newcommand{\diamonds@coveremblem}[1]{\includegraphics[width=0.3\textwidth]{#1}}

% ---------- Title page ----------
\renewcommand{\maketitle}{%
  \begin{titlepage}
    \if@ivoryscreen \pagecolor{ivory} \fi
    \centering
    % Banner: full text-width champagne band with course and team identity
    \noindent\colorbox{champagnetext}{\parbox{\dimexpr\textwidth-2\fboxsep}{%
      \centering\vspace{5pt}{\small\sffamily\color{ivory}\scshape
      \@course\enspace\textperiodcentered\enspace\@team}\vspace{5pt}}}\par
    \vspace*{0.18\textheight}
    {\color{champagne}\rule{0.35\textwidth}{0.6pt}\par}
    \vspace{18pt}
    {\fontsize{34}{40}\selectfont\color{ink}\@title\par}
    \vspace{10pt}
    {\Large\sffamily\color{taupe}\@subtitle\par}
    \vspace{18pt}
    {\color{champagne}\rule{0.35\textwidth}{0.6pt}\par}
    \ifx\@coverimage\@empty\else
      \vfill{\diamonds@coveremblem{\@coverimage}\par}%
    \fi
    \vfill
    {\large\def\and{\unskip\enspace{\color{champagnetext}\textperiodcentered}\enspace}\@author\par}
    \vspace{6pt}
    {\sffamily\color{taupe}\@team\par}
    {\sffamily\color{taupe}\@course\par}
    \vspace{6pt}
    {\sffamily\color{taupe}\@date\par}
  \end{titlepage}}

% ---------- Tables ----------
% \begin{ivorytable}{<caption>}{<label>}{<column spec>} rows \end{ivorytable}
% booktabs rules, alternating pearl rows, caption above (IEEE convention).
\newenvironment{ivorytable}[3]
  {\begin{table}[htbp]\centering\small
   \caption{#1}\label{#2}%
   \rowcolors{2}{pearl!45}{tablebase}%
   \begin{tabular}{#3}\toprule}
  {\bottomrule\end{tabular}\end{table}}
% L{<width>}: ragged-right paragraph column for text-heavy table cells
% (avoids the stretched inter-word spaces of a justified p{} column).
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}

% ---------- Repository paths ----------
% \filepath{docs/research/plan.md}: monospaced path, not a link, that may
% break after "/", ".", "-" and "_" (a \texttt path cannot break at all).
\DeclareUrlCommand\filepath{\urlstyle{tt}%
  \def\UrlBreaks{\do\/\do\.\do\-\do\_}\def\UrlBigBreaks{}}

% ---------- Figures ----------
% Float placement (v0.4.1): LaTeX's defaults (topfraction .7, textfraction .2,
% floatpagefraction .5, topnumber 2, totalnumber 3) let a large figure that just
% misses a text page end up alone on a half-empty float page. These values allow
% more and larger floats on text pages and require float pages to be fuller.
\renewcommand{\topfraction}{0.85}
\renewcommand{\bottomfraction}{0.6}
\renewcommand{\textfraction}{0.12}
\renewcommand{\floatpagefraction}{0.75}
\setcounter{topnumber}{3}
\setcounter{bottomnumber}{2}
\setcounter{totalnumber}{5}
% \ivoryfigure[<width>]{<file in figures/ or graphs/>}{<caption>}{<label>}
\newcommand{\ivoryfigure}[4][0.85\linewidth]{%
  \begin{figure}[htbp]\centering
    \includegraphics[width=#1]{#2}%
    \caption{#3}\label{#4}%
  \end{figure}}

% ---------- Evidence status (v0.4) ----------
% \needsource{<what a source must establish>} marks a claim that still needs
% a verified citation. It prints a discreet marker, and the total count is
% reported in the log at the end of the run. A V4 build must contain none.
% The marker is line-breakable: a break is allowed before it and between its
% two words, so it can never force an overfull line.
\newcounter{needsource}
\newcommand{\diamonds@srcmark}[1]{\textsuperscript{\sffamily\scriptsize\color{taupe}#1}}
\newcommand{\needsource}[1]{%
  \stepcounter{needsource}%
  \typeout{diamonds.cls: needsource \arabic{needsource} (p. \thepage): \detokenize{#1}}%
  \ifhmode\allowbreak\fi
  \diamonds@srcmark{[source}\hskip 0.2em plus 0.1em minus 0.05em\relax
  \diamonds@srcmark{pending]}}
\AtEndDocument{\ifnum\value{needsource}>0
  \if@ivoryfinal
    \ClassError{diamonds}{\arabic{needsource} claim(s) await verified sources (\string\needsource)}{The final option requires every claim to carry a verified citation.}%
  \else
    \ClassWarningNoLine{diamonds}{\arabic{needsource} claim(s) await verified sources (\string\needsource)}%
  \fi\fi}

% \begin{ivorybox}{<label>} ... \end{ivorybox}: callout for definitions,
% assumptions and key points (short content; does not break across pages).
\newenvironment{ivorybox}[1]
  {\par\medskip\noindent\begin{lrbox}{\@tempboxa}%
   \begin{minipage}{\dimexpr\linewidth-2\fboxsep-2\fboxrule\relax}%
   \small{\sffamily\bfseries\color{champagnetext}\MakeUppercase{#1}}\par\smallskip}
  {\end{minipage}\end{lrbox}%
   \fcolorbox{champagne}{pearl!40}{\usebox{\@tempboxa}}\par\medskip}

% ---------- Placeholders ----------
% \todo{...} prints a visible marker. A final build must contain none
% (tests/test_structure.py can enforce this with FINAL=1).
\newcommand{\todo}[1]{%
  \if@ivoryfinal\ClassError{diamonds}{\string\todo\space placeholder in a final build}{Remove every \string\todo\space before a release build.}\fi
  \par\noindent\fcolorbox{champagne}{pearl}{%
    \parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule}{%
      \small\sffamily\color{taupe}\textbf{To do:} #1}}\par}

\endinput
