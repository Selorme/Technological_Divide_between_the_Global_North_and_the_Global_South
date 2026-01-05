import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Set plot style and size
plt.rcParams['figure.figsize'] = (12, 6)
plt.style.use('seaborn-v0_8-whitegrid')

# ====== IMPORT DATA FROM CSV FILES ======

try:
    df_production = pd.read_csv('production_data.csv')
    df_adoption = pd.read_csv('adoption_data.csv')
    print("✓ Data files loaded successfully!\n")
except FileNotFoundError as e:
    print(f"ERROR: Could not find data file - {e}")
    print("Make sure 'production_data.csv' and 'adoption_data.csv' are in the same folder as this script.")
    exit()

# Display the loaded data
print("=== PRODUCTION DATA ===")
print(df_production)
print("\n=== ADOPTION DATA ===")
print(df_adoption)

# ====== VISUALIZATIONS ======

fig = plt.figure(figsize=(20, 14))
gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)

# Plot 1: AI Preparedness Index
ax1 = fig.add_subplot(gs[0, 0])
aipi_data = df_production.dropna(subset=['AIPI'])
colors = ['#2E86AB' if x == 'Global North' else '#A23B72' for x in aipi_data['Region_Type']]
bars1 = ax1.bar(aipi_data['Region'], aipi_data['AIPI'], color=colors)
ax1.set_xlabel('Region', fontsize=11)
ax1.set_ylabel('AI Preparedness Index', fontsize=11)
ax1.set_title('AI Preparedness Index by Region', fontsize=13, fontweight='bold')
ax1.set_ylim(0, 1)
ax1.axhline(y=0.5, color='gray', linestyle='--', linewidth=1, alpha=0.5)

for bar in bars1:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width() / 2., height,
             f'{height:.2f}', ha='center', va='bottom', fontsize=8)

# Plot 2: AI Value Added as % of GDP
ax2 = fig.add_subplot(gs[0, 1])
gdp_data = df_production.dropna(subset=['AI_Value_Added_GDP'])
colors2 = ['#2E86AB' if x == 'Global North' else '#A23B72' for x in gdp_data['Region_Type']]
bars2 = ax2.bar(gdp_data['Region'], gdp_data['AI_Value_Added_GDP'], color=colors2)
ax2.set_xlabel('Region', fontsize=11)
ax2.set_ylabel('% of GDP', fontsize=11)
ax2.set_title('AI-Intensive Sector Value Added (% of GDP)', fontsize=13, fontweight='bold')

for bar in bars2:
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width() / 2., height,
             f'{height:.1f}%', ha='center', va='bottom', fontsize=8)

# Plot 3: Sector Exposure Comparison
ax3 = fig.add_subplot(gs[0, 2])
exposure_data = df_production.dropna(subset=['Tradable_Sector_Exposure'])
x = np.arange(len(exposure_data['Region']))
width = 0.25

bars3_1 = ax3.bar(x - width, exposure_data['Tradable_Sector_Exposure'], width,
                  label='Tradable', color='#06A77D', alpha=0.8)
bars3_2 = ax3.bar(x, exposure_data['Non_Tradable_Sector_Exposure'], width,
                  label='Non-Tradable', color='#F77F00', alpha=0.8)
bars3_3 = ax3.bar(x + width, exposure_data['AI_Intensive_Sector_Exposure'], width,
                  label='AI-Intensive', color='#D62828', alpha=0.8)

ax3.set_xlabel('Region', fontsize=11)
ax3.set_ylabel('Exposure Index', fontsize=11)
ax3.set_title('Sector Exposure by Region', fontsize=13, fontweight='bold')
ax3.set_xticks(x)
ax3.set_xticklabels(exposure_data['Region'], fontsize=8)
ax3.legend(fontsize=9)
ax3.set_ylim(0, 1)

# Plot 4: Internet & Mobile Adoption
ax4 = fig.add_subplot(gs[1, 0])
adoption_clean = df_adoption.dropna(subset=['Internet_Users_Pct'])
x = np.arange(len(adoption_clean['Income_Group']))
width = 0.35

colors_adoption = ['#2E86AB' if t == 'Global North' else '#A23B72' for t in adoption_clean['Region_Type']]
bars4_1 = ax4.bar(x - width / 2, adoption_clean['Internet_Users_Pct'], width,
                  label='Internet Users', color=colors_adoption, alpha=0.8)
bars4_2 = ax4.bar(x + width / 2, adoption_clean['Mobile_Internet_Pct'], width,
                  label='Mobile Internet', color=colors_adoption, alpha=0.5)

ax4.set_xlabel('Income Group', fontsize=11)
ax4.set_ylabel('% of Population', fontsize=11)
ax4.set_title('Internet & Mobile Adoption by Income Group', fontsize=13, fontweight='bold')
ax4.set_xticks(x)
ax4.set_xticklabels(adoption_clean['Income_Group'], fontsize=9)
ax4.legend(fontsize=9)
ax4.set_ylim(0, 100)

# Plot 5: Fixed Broadband vs Digital Payments
ax5 = fig.add_subplot(gs[1, 1])
x = np.arange(len(adoption_clean['Income_Group']))
width = 0.35

bars5_1 = ax5.bar(x - width / 2, adoption_clean['Fixed_Broadband_Per100'], width,
                  label='Fixed Broadband (per 100)', color='#06A77D', alpha=0.8)
bars5_2 = ax5.bar(x + width / 2, adoption_clean['Digital_Payment_Pct'], width,
                  label='Digital Payments (%)', color='#D62828', alpha=0.8)

ax5.set_xlabel('Income Group', fontsize=11)
ax5.set_ylabel('Value', fontsize=11)
ax5.set_title('Fixed Broadband & Digital Payments', fontsize=13, fontweight='bold')
ax5.set_xticks(x)
ax5.set_xticklabels(adoption_clean['Income_Group'], fontsize=9)
ax5.legend(fontsize=9)

# Plot 6: Firms Internet & Cloud Usage
ax6 = fig.add_subplot(gs[1, 2])
firms_data = df_adoption.dropna(subset=['Firms_Internet_Pct'])
if len(firms_data) > 0:
    x = np.arange(len(firms_data['Income_Group']))
    width = 0.35

    bars6_1 = ax6.bar(x - width / 2, firms_data['Firms_Internet_Pct'], width,
                      label='Firms w/ Internet', color='#2E86AB', alpha=0.8)
    bars6_2 = ax6.bar(x + width / 2, firms_data['Firms_Cloud_Pct'], width,
                      label='Firms w/ Cloud', color='#A23B72', alpha=0.8)

    ax6.set_xlabel('Income Group', fontsize=11)
    ax6.set_ylabel('% of Firms', fontsize=11)
    ax6.set_title('Business Technology Adoption', fontsize=13, fontweight='bold')
    ax6.set_xticks(x)
    ax6.set_xticklabels(firms_data['Income_Group'], fontsize=9)
    ax6.legend(fontsize=9)
    ax6.set_ylim(0, 100)
else:
    ax6.text(0.5, 0.5, 'Insufficient Data\nfor Firms Analysis',
             ha='center', va='center', fontsize=12, color='gray')
    ax6.set_title('Business Technology Adoption', fontsize=13, fontweight='bold')

# Plot 7: North vs South Digital Divide
ax7 = fig.add_subplot(gs[2, 0])
north_data = df_adoption[df_adoption['Region_Type'] == 'Global North'].dropna(subset=['Internet_Users_Pct'])
south_data = df_adoption[df_adoption['Region_Type'] == 'Global South'].dropna(subset=['Internet_Users_Pct'])

if len(north_data) > 0 and len(south_data) > 0:
    north_avg = north_data[['Internet_Users_Pct', 'Mobile_Internet_Pct', 'Digital_Payment_Pct']].iloc[0]
    south_avg = south_data[['Internet_Users_Pct', 'Mobile_Internet_Pct', 'Digital_Payment_Pct']].mean()

    categories = ['Internet\nUsers', 'Mobile\nInternet', 'Digital\nPayments']
    north_values = [north_avg['Internet_Users_Pct'], north_avg['Mobile_Internet_Pct'], north_avg['Digital_Payment_Pct']]
    south_values = [south_avg['Internet_Users_Pct'], south_avg['Mobile_Internet_Pct'], south_avg['Digital_Payment_Pct']]

    x_pos = np.arange(len(categories))
    width = 0.35

    bars7_1 = ax7.bar(x_pos - width / 2, north_values, width, label='Global North', color='#2E86AB')
    bars7_2 = ax7.bar(x_pos + width / 2, south_values, width, label='Global South', color='#A23B72')

    ax7.set_ylabel('% of Population', fontsize=11)
    ax7.set_title('Global North vs South: Digital Divide', fontsize=13, fontweight='bold')
    ax7.set_xticks(x_pos)
    ax7.set_xticklabels(categories, fontsize=9)
    ax7.legend(fontsize=9)
    ax7.set_ylim(0, 100)

    for bars in [bars7_1, bars7_2]:
        for bar in bars:
            height = bar.get_height()
            ax7.text(bar.get_x() + bar.get_width() / 2., height,
                     f'{height:.0f}%', ha='center', va='bottom', fontsize=8)

# Plot 8: AI Intensive Sector Exposure
ax8 = fig.add_subplot(gs[2, 1])
ai_intensive_data = df_production.dropna(subset=['AI_Intensive_Sector_Exposure'])
colors8 = ['#2E86AB' if x == 'Global North' else '#A23B72' for x in ai_intensive_data['Region_Type']]
bars8 = ax8.bar(ai_intensive_data['Region'], ai_intensive_data['AI_Intensive_Sector_Exposure'], color=colors8)
ax8.set_xlabel('Region', fontsize=11)
ax8.set_ylabel('Exposure Index', fontsize=11)
ax8.set_title('AI-Intensive Sector Exposure by Region', fontsize=13, fontweight='bold')
ax8.set_ylim(0, 1)

for bar in bars8:
    height = bar.get_height()
    ax8.text(bar.get_x() + bar.get_width() / 2., height,
             f'{height:.2f}', ha='center', va='bottom', fontsize=8)

# Plot 9: Complete Adoption Overview
ax9 = fig.add_subplot(gs[2, 2])
adoption_overview = df_adoption.dropna(subset=['Internet_Users_Pct'])
metrics = ['Internet_Users_Pct', 'Mobile_Internet_Pct', 'Digital_Payment_Pct']
x = np.arange(len(metrics))
width = 0.2

for i, row in adoption_overview.iterrows():
    color = '#2E86AB' if row['Region_Type'] == 'Global North' else '#A23B72'
    offset = (i - len(adoption_overview) / 2) * width
    values = [row['Internet_Users_Pct'], row['Mobile_Internet_Pct'], row['Digital_Payment_Pct']]
    ax9.bar(x + offset, values, width, label=row['Income_Group'], color=color, alpha=0.7)

ax9.set_ylabel('% of Population', fontsize=11)
ax9.set_title('Adoption Metrics Overview', fontsize=13, fontweight='bold')
ax9.set_xticks(x)
ax9.set_xticklabels(['Internet', 'Mobile', 'Digital Pay'], fontsize=9)
ax9.legend(fontsize=8)
ax9.set_ylim(0, 100)

plt.savefig('global_tech_divide_analysis.png', dpi=300, bbox_inches='tight')
print("\n✓ Visualizations saved as 'global_tech_divide_analysis.png'")
plt.show()

# ====== SUMMARY STATISTICS ======
print("\n=== SUMMARY STATISTICS ===")
print(f"\nProduction Metrics:")
print(
    f"  Average AIPI - Global North: {df_production[df_production['Region_Type'] == 'Global North']['AIPI'].mean():.2f}")
print(
    f"  Average AIPI - Global South: {df_production[df_production['Region_Type'] == 'Global South']['AIPI'].mean():.2f}")
print(
    f"  Average AI-Intensive Exposure - Global North: {df_production[df_production['Region_Type'] == 'Global North']['AI_Intensive_Sector_Exposure'].mean():.2f}")
print(
    f"  Average AI-Intensive Exposure - Global South: {df_production[df_production['Region_Type'] == 'Global South']['AI_Intensive_Sector_Exposure'].mean():.2f}")

print(f"\nAdoption Metrics:")
adoption_clean = df_adoption.dropna(subset=['Internet_Users_Pct'])
print(
    f"  Internet Access Gap (HIC vs LIC): {adoption_clean.iloc[0]['Internet_Users_Pct'] - adoption_clean.iloc[-1]['Internet_Users_Pct']:.0f} percentage points")
print(
    f"  Mobile Internet Gap (HIC vs LIC): {adoption_clean.iloc[0]['Mobile_Internet_Pct'] - adoption_clean.iloc[-1]['Mobile_Internet_Pct']:.0f} percentage points")
print(
    f"  Digital Payment Gap (HIC vs LIC): {adoption_clean.iloc[0]['Digital_Payment_Pct'] - adoption_clean.iloc[-1]['Digital_Payment_Pct']:.0f} percentage points")