"""
woodlark_project2_analytics.py -- Freight Cost & Transit Time
Employer: Woodlark Logistics Canada | Author: Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr
"""
import numpy as np,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
SEED=1501;CONTRACT=2440;BASE_TT=22.4
LGREY="#F5F5F5";NAVY="#1B3A5C";TEAL="#00897B";RED="#C62828"
rng=np.random.default_rng(SEED);months=np.arange(1,25)
cost=CONTRACT+rng.normal(0,130,24)+4*months;cost=np.clip(cost,CONTRACT-350,CONTRACT+420)
tt=BASE_TT+rng.normal(0,1.4,24);tt=np.clip(tt,BASE_TT-3.5,BASE_TT+4.0)
fig,ax1=plt.subplots(figsize=(11.5,4),facecolor=LGREY);ax1.set_facecolor(LGREY)
ax1.bar(months,cost,color=TEAL,alpha=0.75,label="Freight Cost (CAD)")
ax2=ax1.twinx();ax2.plot(months,tt,color=RED,lw=2.2,marker="s",ms=4,label="Transit Time (days)")
ax1.set_xlabel("Month");ax1.set_ylabel("Freight Cost (CAD)",color=TEAL);ax2.set_ylabel("Transit Days",color=RED)
ax1.set_xticks(months);ax1.tick_params(axis="x",labelsize=7)
fig.legend(loc="upper left",bbox_to_anchor=(0.07,0.93),fontsize=8,framealpha=0.85)
ax1.set_title("Freight Cost & Transit Time -- 24 Months",color=NAVY,fontsize=12,fontweight="bold")
fig.savefig("woodlark_project2_chart.png",dpi=150,bbox_inches="tight",facecolor=LGREY);plt.close(fig)
print(f"Peak: ${np.max(cost):.0f} | Trough: ${np.min(cost):.0f} | TT: {np.max(tt):.1f}d")
