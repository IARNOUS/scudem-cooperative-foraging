import csv
u={(s,int(t),a,b):float(m) for s,t,a,b,k,m in list(csv.reader(open('payoffs.csv')))[1:]}
A='HDSIXY'
with open('tables.tex','w') as f:
 def p(x):print(x,file=f)
 p(r'''\documentclass[10pt]{article}
\usepackage[margin=0.85in]{geometry}
\usepackage{booktabs}
\begin{document}''')
 for t in (300,200,450,600):
  p(r'\section*{Supplementary payoffs at time '+str(t)+'}')
  p(r'''Each entry is mean individual intake for the row policy against the column policy, averaged across roles on 100 matched landscapes per sample. Bold entries maximize each column before rounding (numerical tie tolerance $10^{-8}$). Read the transposed entry for the partner.
  
\medskip
\noindent Listeners $H,D,S$ report honestly, attempt deception or stay silent. Ignorers $I,X,Y$ stay silent, attempt deception or report honestly, respectively. Ignored messages have no effect on paths. The analysis reuses the nine baseline profiles.''')
  for s,name in [('part','Original validation'),('repeat','Fresh landscapes')]:
   p(r'\subsection*{'+name+r'}\begin{center}\begin{tabular}{lrrrrrr}\toprule Own & H&D&S&I&X&Y\\\midrule')
   def best(a,b):return u[s,t,a,b]>=max(u[s,t,c,b] for c in A)-1e-8
   for a in A:
    p(a+' & '+' & '.join((r'\textbf{%.2f}' if best(a,b) else '%.2f')%u[s,t,a,b] for b in A)+r'\\')
   p(r'\bottomrule\end{tabular}\end{center} Pure equilibria are '+', '.join(a+b for a in A for b in A if best(a,b) and best(b,a))+'.')
  p(r'\clearpage')
 p(r'\end{document}')
