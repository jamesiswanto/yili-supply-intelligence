import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from engine import BASE, cases, ROUTES, run_agents

st.set_page_config(page_title='Yili | Supply Intelligence', page_icon='🥛', layout='wide')
st.title('YILI | Supply Intelligence')
st.caption('AI-assisted supply chain control tower • Academic prototype • Synthetic data only')

def load_case():
    p = {**BASE, **cases[st.session_state.scenario]}
    for key, value in p.items():
        st.session_state[key] = ', '.join(map(str,value)) if key == 'sales' else value
    st.session_state.approved = False

with st.sidebar:
    st.header('Scenario configuration')
    st.selectbox('Scenario preset', list(cases), key='scenario', on_change=load_case)
    if 'supply' not in st.session_state:
        load_case()
    st.subheader('Demand and supply')
    for key,label in [('supply','Raw milk supply (t)'),('orders','Distributor orders (t)'),('other','Other confirmed requirements (t)'),('inventory','Usable ambient inventory (t)')]:
        st.number_input(label, min_value=0, step=1, key=key)
    st.text_input('Historical weekly sell-through (t, comma separated)', key='sales')
    st.subheader('Allocation constraints')
    for key,label in [('chilled_demand','Additional chilled demand (t)'),('cheese_demand','Additional cheese / cream demand (t)'),('chilled_plant','Chilled plant capacity (t)'),('cold_chain','Cold-chain capacity (t)'),('cheese_plant','Cheese plant capacity (t)'),('powder_capacity','Powder capacity (t)')]:
        st.number_input(label, min_value=0, step=1, key=key)
    with st.expander('Financial assumptions (RMB/t)'):
        for key,label in [('chilled_margin','Chilled contribution'),('cheese_margin','Cheese / cream contribution'),('powder_margin','Powder contribution')]:
            st.number_input(label, step=50, key=key)
    st.caption('Results update when inputs change.')

p = {key: st.session_state[key] for key in BASE}
try:
    p['sales'] = [float(x.strip()) for x in p['sales'].split(',')]
    a,b,c,status = run_agents(p, verbose=False)
except (ValueError,TypeError) as e:
    st.error(f'Invalid input: {e}'); st.stop()

# Reset approval when any input changes.
signature = repr(p)
if st.session_state.get('last_signature') != signature:
    st.session_state.approved = False
    st.session_state.last_signature = signature

cols = st.columns(4)
for col,label,value in zip(cols,['Raw milk supply','Demand forecast','Order gap','Surplus / (shortage)'],[p['supply'],a['forecast'],a['gap'],b['surplus']]):
    col.metric(label,f'{value:,.1f} t')
st.subheader('Agent activity')
st.write('**Agent A — Demand sensing:**', 'Order-cap review requested.' if a['alert'] else 'No order-gap alert.')
st.caption(f"Net ambient requirement after usable inventory: {a['required']:,.1f} t.")
st.write('**Agent B — Allocation:**', b['status'])
st.write('**Agent C — Farm coordination:**', c)
if b['status'] != 'FEASIBLE':
    st.error('Escalate to human planners. No feasible plan; no execution.'); st.stop()

st.subheader('Financial impact')
cols=st.columns(3)
cols[0].metric('Optimized contribution',f"RMB {b['value']:,.0f}")
cols[1].metric('Increment vs powder-only', 'N/A' if b['gain'] is None else f"RMB {b['gain']:,.0f}")
cols[2].metric('Powder-bound milk reduction','N/A' if b['reduction'] is None else f"{b['reduction']:.1f}%")
if b['baseline'] is None:
    st.warning('Powder-only benchmark is infeasible; incremental contribution is not comparable.')
else:
    st.caption(f"Powder-only contribution: RMB {b['baseline_value']:,.0f}.")
st.caption('Hypothetical operating contribution; excludes implementation costs, common fixed costs and taxes.')
st.subheader('Production allocation')
base=b['baseline']; names=['Optimized'] if base is None else ['Powder-only','Optimized']; arr=np.array([b['x']]) if base is None else np.array([base,b['x']])
fig,ax=plt.subplots(figsize=(9,2.8)); left=np.zeros(len(names))
for i,(route,color) in enumerate(zip(ROUTES,['#4382BA','#3C9870','#D99A42'])):
    ax.barh(names,arr[:,i],left=left,label=route,color=color)
    for j,v in enumerate(arr[:,i]):
        if v>0: ax.text(left[j]+v/2,j,f'{v:g} t',ha='center',va='center',color='white',fontsize=9)
    left+=arr[:,i]
ax.invert_yaxis(); ax.set_xlabel('Raw milk input equivalents (tonnes)'); ax.legend(loc='upper center',bbox_to_anchor=(.5,-.25),ncol=3,frameon=False); fig.tight_layout(); st.pyplot(fig); plt.close(fig)
st.dataframe(pd.DataFrame({'Product route':ROUTES,'Capacity (t)':b['caps'],'Powder-only (t)':base if base is not None else [np.nan]*3,'Recommended (t)':b['x'],'Margin (RMB/t)':b['margins'],'Contribution (RMB)':b['x']*b['margins']}).round(2),hide_index=True)
st.subheader('Human decision control')
if st.button('Simulate approval',disabled=st.session_state.approved):
    st.session_state.approved=True
if st.session_state.approved: st.success('SIMULATED APPROVAL — no real execution')
else: st.info('PENDING HUMAN APPROVAL')
with st.expander('Methodology and limitations'):
    st.write('Agent A: linear trend regression. Agent B: SciPy linear programming with demand and capacity bounds. Agent C: rule-based persistence alert. This is a bounded decision-support simulation, not an autonomous LLM agent. All figures are hypothetical; no connection to Yili systems.')
