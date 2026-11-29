from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
r=Path(__file__).resolve().parents[1];fig,ax=plt.subplots(figsize=(8,6),dpi=150);ax.set_xlim(0,10);ax.set_ylim(0,8);ax.axis('off')
boxes=[(0.4,6.35,4.1,1,'Matched random landscape\nKnown sites, unknown food'),(5.5,6.35,4.1,1,'Choose parameter settings\nFrequency, reach, detail, deception'),(.4,4.7,4.1,1.1,'Choose target; move and feed\nTravel and food-depletion ODEs'),(5.5,4.7,4.1,1.1,'Inspect / exchange reports\nOwn observations + signed beliefs'),(.4,2.95,4.1,1.1,'Record food and messages\nAccuracy, distance, time to 90%'),(5.5,2.95,4.1,1.1,'Repeat on common worlds\nCompare all 486 grid settings'),(.4,.9,4.1,1.25,'Validate on fresh worlds\nCompare controls and sensitivity'),(5.5,.9,4.1,1.25,'Select using training only\nFood at T=300; collection speed')]
for x,y,w,h,text in boxes:
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.06,rounding_size=.12',facecolor='#edf3ee',edgecolor='#21634d',linewidth=1.2));ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=11,color='#253c34')
def ar(p,q):ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=14,color='#e2a137',lw=2))
ar((4.6,6.85),(5.4,6.85));ar((7.55,6.25),(7.55,5.9));ar((5.4,5.25),(4.6,5.25));ar((2.45,4.6),(2.45,4.15));ar((4.6,3.5),(5.4,3.5));ar((7.55,2.85),(7.55,2.25));ar((5.4,1.5),(4.6,1.5));ax.text(5,7.8,'From movement rules to validated conclusions',ha='center',va='center',fontsize=17,fontweight='bold',color='#21533f');fig.tight_layout();fig.savefig(r/'figures/13_flowchart.png');fig.savefig(r/'figures/13_flowchart.pdf')
