import numpy as np
import pandas as pd
from scipy.optimize import linprog
import matplotlib.pyplot as plt

ROUTES = ['Chilled milk', 'Cheese and cream', 'Industrial powder']
BASE = dict(supply=1000, other=400, orders=600, sales=[510, 495, 480, 465], inventory=0, chilled_demand=60, cheese_demand=50, chilled_plant=100, cold_chain=80, cheese_plant=70, powder_capacity=300, chilled_margin=800, cheese_margin=1000, powder_margin=-200)

def demand_agent(p):
    y = np.asarray(p['sales'], dtype=float)
    if len(y) < 3 or not np.all(np.isfinite(y)) or np.any(y < 0):
        raise ValueError('Provide at least three nonnegative sales observations.')
    slope, intercept = np.polyfit(np.arange(len(y)), y, 1)
    forecast = max(0, round(float(intercept + slope * len(y)), 6))
    required = max(0, forecast - p['inventory'])
    gap = p['orders'] - required
    alert = bool(p['orders'] > 0 and gap / p['orders'] >= 0.1)
    return dict(forecast=forecast, required=required, gap=gap, alert=alert)

def allocation_agent(p, a):
    keys = ['supply', 'other', 'orders', 'inventory', 'chilled_demand', 'cheese_demand', 'chilled_plant', 'cold_chain', 'cheese_plant', 'powder_capacity']
    if any((not np.isfinite(p[k]) or p[k] < 0 for k in keys)):
        raise ValueError('Volume and capacity inputs must be finite and nonnegative.')
    surplus = round(p['supply'] - p['other'] - a['required'], 6)
    if surplus < 0:
        return dict(status='ESCALATE: core demand exceeds supply', surplus=surplus)
    caps = np.array([min(p['chilled_demand'], p['chilled_plant'], p['cold_chain']), min(p['cheese_demand'], p['cheese_plant']), p['powder_capacity']], float)
    margins = np.array([p['chilled_margin'], p['cheese_margin'], p['powder_margin']], float)
    if not np.all(np.isfinite(margins)):
        raise ValueError('Margins must be finite.')
    lp = linprog(-margins, A_eq=[[1, 1, 1]], b_eq=[surplus], bounds=[(0, float(cap)) for cap in caps], method='highs')
    if not lp.success:
        return dict(status='ESCALATE: no feasible allocation', surplus=surplus)
    x = np.round(lp.x, 6)
    baseline = np.array([0, 0, surplus], float) if surplus <= caps[2] else None
    value = float(x @ margins)
    baseline_value = float(baseline @ margins) if baseline is not None else None
    return dict(status='FEASIBLE', surplus=surplus, x=x, caps=caps, margins=margins, baseline=baseline, value=value, baseline_value=baseline_value, gain=value - baseline_value if baseline is not None else None, reduction=100 * (surplus - x[2]) / surplus if surplus > 0 and baseline is not None else None)

def farm_agent(p, a):
    persistent = bool(a['alert'] and p['orders'] > 0 and all((s <= 0.9 * p['orders'] for s in p['sales'][-3:])))
    return 'Persistent mismatch: request 6–18 month review with Youran and partner farms; assess flexible future volumes. No contract changes.' if persistent else 'Monitor next cycle; no persistent mismatch flagged.'

def run_agents(p, approved=False, verbose=True):
    a = demand_agent(p)
    b = allocation_agent(p, a)
    c = farm_agent(p, a)
    status = 'ESCALATED — no execution' if b['status'] != 'FEASIBLE' else 'SIMULATED APPROVAL — no real execution' if approved else 'PENDING HUMAN APPROVAL'
    if verbose:
        print(f"A | Forecast: {a['forecast']:,.0f} t; net requirement: {a['required']:,.0f} t; order gap: {a['gap']:,.0f} t")
        print('    Order-cap review requested.' if a['alert'] else '    No order-gap alert.')
        print(f"B | {b['status']}; surplus: {b['surplus']:,.0f} t")
        if b['status'] == 'FEASIBLE':
            print(pd.DataFrame({'Route': ROUTES, 'Feasible cap (t)': b['caps'], 'Powder-only (t)': b['baseline'] if b['baseline'] is not None else [np.nan] * 3, 'Recommended (t)': b['x'], 'Margin (RMB/t)': b['margins'], 'Contribution (RMB)': b['x'] * b['margins']}))
            print(f"    Contribution: RMB {b['value']:,.0f}")
            if b['gain'] is not None:
                print(f"    Increment vs powder-only: RMB {b['gain']:,.0f}")
            else:
                print('    Powder-only baseline infeasible.')
        print('C | ' + c)
        print('CONTROL | ' + status)
    return (a, b, c, status)

cases = {'Base': {}, 'Weak alternative demand': dict(chilled_demand=20, cheese_demand=10), 'No alternative demand': dict(chilled_demand=0, cheese_demand=0), 'High cold-chain cost': dict(chilled_margin=-300), 'Cold-chain bottleneck': dict(cold_chain=20), 'Severe ambient decline': dict(sales=[510, 480, 440, 400]), 'Insufficient processing capacity': dict(powder_capacity=20, chilled_demand=0, cheese_demand=0)}

