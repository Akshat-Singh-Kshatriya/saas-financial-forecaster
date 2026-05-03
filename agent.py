import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('WA_Fn-UseC_-Telco-Customer-Churn.csv')

active_customers = df[df['Churn'] == 'No']
current_mrr = active_customers['MonthlyCharges'].sum()
current_arr = current_mrr * 12

churned_customers = df[df['Churn'] == 'Yes']
churned_mrr = churned_customers['MonthlyCharges'].sum()
revenue_churn_rate = churned_mrr / (current_mrr + churned_mrr)

active_user_count = len(active_customers)
arpu = current_mrr / active_user_count
ltv = arpu / revenue_churn_rate

print(f"--- SAAS UNIT ECONOMICS & BASELINES ---")
print(f"MRR: ${current_mrr:,.0f} | ARR: ${current_arr:,.0f}")
print(f"ARPU: ${arpu:,.2f} | Revenue Churn: {revenue_churn_rate*100:.2f}%")
print(f"Customer Lifetime Value (LTV): ${ltv:,.2f}\n")


def project_cash_runway(starting_cash, mrr, fixed_costs, growth_rate, churn_rate, months=12):
    cash = starting_cash
    cash_history = [cash]
    
    for month in range(1, months + 1):
        new_revenue = mrr * growth_rate
        lost_revenue = mrr * churn_rate
        mrr = mrr + new_revenue - lost_revenue
        
        net_burn = fixed_costs - mrr
        cash -= net_burn
        
        cash_history.append(cash)
        
    return cash_history

STARTING_CASH = 2_000_000
FIXED_COSTS = 350_000

base_cash = project_cash_runway(
    STARTING_CASH, current_mrr, FIXED_COSTS, growth_rate=0.03, churn_rate=revenue_churn_rate
)
optimistic_cash = project_cash_runway(
    STARTING_CASH, current_mrr, FIXED_COSTS, growth_rate=0.06, churn_rate=(revenue_churn_rate * 0.5) 
)
pessimistic_cash = project_cash_runway(
    STARTING_CASH, current_mrr, FIXED_COSTS, growth_rate=0.01, churn_rate=(revenue_churn_rate * 1.5) 
)


fig, ax = plt.subplots(figsize=(10, 6), facecolor='white')
ax.set_facecolor('white')

ax.plot(range(13), base_cash, label='Base Case (Historical)', color='#1f77b4', linewidth=2, linestyle='-')
ax.plot(range(13), optimistic_cash, label='Optimistic (Improved LTV)', color='#2ca02c', linewidth=2, linestyle='--')
ax.plot(range(13), pessimistic_cash, label='Pessimistic (High Churn)', color='#d62728', linewidth=2, linestyle=':')

ax.axhline(0, color='#333333', linewidth=2)

ax.set_title('SaaS Cash Runway Forecast (12 Months)', fontsize=14, fontweight='bold', color='black')
ax.set_xlabel('Months from Today', fontsize=12, color='black')
ax.set_ylabel('Bank Balance ($)', fontsize=12, color='black')
ax.tick_params(colors='black')
for spine in ax.spines.values():
    spine.set_color('black')

ax.legend(loc='lower left', frameon=True, facecolor='white', edgecolor='black', labelcolor='black')
ax.grid(True, linestyle='-', color='black', alpha=0.1)

plt.tight_layout()
plt.show()