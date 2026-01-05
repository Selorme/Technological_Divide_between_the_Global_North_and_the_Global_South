import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Set plot style
plt.style.use('seaborn-v0_8-whitegrid')

# ====== IMPORT DATA ======
try:
    df_production = pd.read_csv('production_data.csv')
    df_adoption = pd.read_csv('adoption_data.csv')
    print("✓ Data files loaded successfully!\n")
except FileNotFoundError as e:
    print(f"ERROR: {e}")
    exit()

# ====== CREATE DIVERSE VISUALIZATIONS ======

fig = plt.figure(figsize=(20, 16))
gs = fig.add_gridspec(4, 3, hspace=0.4, wspace=0.3)

# ========== 1. LINE CHART: AIPI Trend ==========
ax1 = fig.add_subplot(gs[0, 0])
aipi_data = df_production.dropna(subset=['AIPI']).sort_values('AIPI', ascending=False)
north = aipi_data[aipi_data['Region_Type'] == 'Global North']
south = aipi_data[aipi_data['Region_Type'] == 'Global South']

ax1.plot(range(len(north)), north['AIPI'], marker='o', linewidth=2,
         markersize=8, color='#2E86AB', label='Global North')
ax1.plot(range(len(south)), south['AIPI'], marker='s', linewidth=2,
         markersize=8, color='#A23B72', label='Global South')
ax1.set_xlabel('Region Rank', fontsize=11)
ax1.set_ylabel('AI Preparedness Index', fontsize=11)
ax1.set_title('Line Chart: AIPI by Region', fontsize=13, fontweight='bold')
ax1.legend()
ax1.grid(True, alpha=0.3)

# ========== 2. SCATTER PLOT: AIPI vs AI Value Added ==========
ax2 = fig.add_subplot(gs[0, 1])
scatter_data = df_production.dropna(subset=['AIPI', 'AI_Value_Added_GDP'])
colors_scatter = ['#2E86AB' if x == 'Global North' else '#A23B72' for x in scatter_data['Region_Type']]

ax2.scatter(scatter_data['AIPI'], scatter_data['AI_Value_Added_GDP'],
           s=200, c=colors_scatter, alpha=0.6, edgecolors='black', linewidth=1.5)

# Add region labels to points
for idx, row in scatter_data.iterrows():
    ax2.annotate(row['Region'], (row['AIPI'], row['AI_Value_Added_GDP']),
                fontsize=9, ha='center', va='bottom')

ax2.set_xlabel('AI Preparedness Index', fontsize=11)
ax2.set_ylabel('AI Value Added (% of GDP)', fontsize=11)
ax2.set_title('Scatter Plot: AIPI vs Economic Impact', fontsize=13, fontweight='bold')
ax2.grid(True, alpha=0.3)

# ========== 3. PIE CHART: Global North vs South AIPI Share ==========
ax3 = fig.add_subplot(gs[0, 2])
north_avg_aipi = df_production[df_production['Region_Type']=='Global North']['AIPI'].mean()
south_avg_aipi = df_production[df_production['Region_Type']=='Global South']['AIPI'].mean()

sizes = [north_avg_aipi, south_avg_aipi]
labels = ['Global North', 'Global South']
colors_pie = ['#2E86AB', '#A23B72']
explode = (0.05, 0)

ax3.pie(sizes, explode=explode, labels=labels, colors=colors_pie, autopct='%1.1f%%',
        shadow=True, startangle=90, textprops={'fontsize': 11})
ax3.set_title('Pie Chart: Average AIPI Distribution', fontsize=13, fontweight='bold')

# ========== 4. AREA CHART: Sector Exposure Stacked ==========
ax4 = fig.add_subplot(gs[1, 0])
exposure_data = df_production.dropna(subset=['Tradable_Sector_Exposure']).sort_values('Region')

x = range(len(exposure_data))
ax4.fill_between(x, 0, exposure_data['Tradable_Sector_Exposure'],
                 alpha=0.7, color='#06A77D', label='Tradable')
ax4.fill_between(x, exposure_data['Tradable_Sector_Exposure'],
                 exposure_data['Tradable_Sector_Exposure'] + exposure_data['Non_Tradable_Sector_Exposure'],
                 alpha=0.7, color='#F77F00', label='Non-Tradable')
ax4.fill_between(x, exposure_data['Tradable_Sector_Exposure'] + exposure_data['Non_Tradable_Sector_Exposure'],
                 exposure_data['Tradable_Sector_Exposure'] + exposure_data['Non_Tradable_Sector_Exposure'] + exposure_data['AI_Intensive_Sector_Exposure'],
                 alpha=0.7, color='#D62828', label='AI-Intensive')

ax4.set_xticks(x)
ax4.set_xticklabels(exposure_data['Region'], rotation=45, fontsize=9)
ax4.set_ylabel('Cumulative Exposure', fontsize=11)
ax4.set_title('Area Chart: Stacked Sector Exposure', fontsize=13, fontweight='bold')
ax4.legend()
ax4.grid(True, alpha=0.3)

# ========== 5. HORIZONTAL BAR CHART: Internet Adoption ==========
ax5 = fig.add_subplot(gs[1, 1])
adoption_clean = df_adoption.dropna(subset=['Internet_Users_Pct']).sort_values('Internet_Users_Pct')
colors_h = ['#2E86AB' if x == 'Global North' else '#A23B72' for x in adoption_clean['Region_Type']]

ax5.barh(adoption_clean['Income_Group'], adoption_clean['Internet_Users_Pct'], color=colors_h)
ax5.set_xlabel('% of Population', fontsize=11)
ax5.set_title('Horizontal Bar: Internet User Penetration', fontsize=13, fontweight='bold')
ax5.grid(True, alpha=0.3, axis='x')

# Add value labels
for i, (idx, row) in enumerate(adoption_clean.iterrows()):
    ax5.text(row['Internet_Users_Pct'] + 2, i, f"{row['Internet_Users_Pct']:.0f}%",
            va='center', fontsize=10)

# ========== 6. SCATTER PLOT: Internet vs Digital Payments ==========
ax6 = fig.add_subplot(gs[1, 2])
adoption_scatter = df_adoption.dropna(subset=['Internet_Users_Pct', 'Digital_Payment_Pct'])
colors_scatter2 = ['#2E86AB' if x == 'Global North' else '#A23B72' for x in adoption_scatter['Region_Type']]
sizes_scatter = [200] * len(adoption_scatter)

ax6.scatter(adoption_scatter['Internet_Users_Pct'], adoption_scatter['Digital_Payment_Pct'],
           s=sizes_scatter, c=colors_scatter2, alpha=0.6, edgecolors='black', linewidth=1.5)

# Add labels
for idx, row in adoption_scatter.iterrows():
    ax6.annotate(row['Income_Group'],
                (row['Internet_Users_Pct'], row['Digital_Payment_Pct']),
                fontsize=9, ha='center', va='bottom')

ax6.set_xlabel('Internet Users (%)', fontsize=11)
ax6.set_ylabel('Digital Payment Adoption (%)', fontsize=11)
ax6.set_title('Scatter: Internet vs Digital Payments', fontsize=13, fontweight='bold')
ax6.grid(True, alpha=0.3)

# ========== 7. MULTI-LINE CHART: Adoption Metrics ==========
ax7 = fig.add_subplot(gs[2, 0])
adoption_clean = df_adoption.dropna(subset=['Internet_Users_Pct'])
x = range(len(adoption_clean))

ax7.plot(x, adoption_clean['Internet_Users_Pct'], marker='o', linewidth=2.5,
        markersize=8, label='Internet Users', color='#2E86AB')
ax7.plot(x, adoption_clean['Mobile_Internet_Pct'], marker='s', linewidth=2.5,
        markersize=8, label='Mobile Internet', color='#06A77D')
ax7.plot(x, adoption_clean['Digital_Payment_Pct'], marker='^', linewidth=2.5,
        markersize=8, label='Digital Payments', color='#D62828')

ax7.set_xticks(x)
ax7.set_xticklabels(adoption_clean['Income_Group'], fontsize=10)
ax7.set_ylabel('% of Population', fontsize=11)
ax7.set_title('Multi-Line: Adoption Trends by Income Group', fontsize=13, fontweight='bold')
ax7.legend()
ax7.grid(True, alpha=0.3)

# ========== 8. GROUPED BAR CHART: Production Metrics ==========
ax8 = fig.add_subplot(gs[2, 1])
prod_clean = df_production.dropna(subset=['AIPI', 'AI_Intensive_Sector_Exposure'])
x = np.arange(len(prod_clean))
width = 0.35

bars1 = ax8.bar(x - width/2, prod_clean['AIPI'], width, label='AIPI', color='#2E86AB', alpha=0.8)
bars2 = ax8.bar(x + width/2, prod_clean['AI_Intensive_Sector_Exposure'], width,
               label='AI Exposure', color='#A23B72', alpha=0.8)

ax8.set_ylabel('Index Value', fontsize=11)
ax8.set_title('Grouped Bar: AIPI vs AI Exposure', fontsize=13, fontweight='bold')
ax8.set_xticks(x)
ax8.set_xticklabels(prod_clean['Region'], rotation=45, fontsize=9)
ax8.legend()
ax8.grid(True, alpha=0.3, axis='y')

# ========== 9. DONUT CHART: Adoption Distribution ==========
ax9 = fig.add_subplot(gs[2, 2])
adoption_avg = df_adoption.dropna(subset=['Internet_Users_Pct'])
sizes_donut = adoption_avg['Internet_Users_Pct'].tolist()
labels_donut = adoption_avg['Income_Group'].tolist()
colors_donut = ['#2E86AB' if x == 'Global North' else '#A23B72' for x in adoption_avg['Region_Type']]

wedges, texts, autotexts = ax9.pie(sizes_donut, labels=labels_donut, colors=colors_donut,
                                    autopct='%1.1f%%', startangle=90, pctdistance=0.85,
                                    textprops={'fontsize': 10})

# Draw circle in center for donut effect
centre_circle = plt.Circle((0, 0), 0.70, fc='white')
ax9.add_artist(centre_circle)
ax9.set_title('Donut Chart: Internet User Share', fontsize=13, fontweight='bold')

# ========== 10. BOX PLOT: AIPI Distribution ==========
ax10 = fig.add_subplot(gs[3, 0])
north_aipi = df_production[df_production['Region_Type']=='Global North']['AIPI'].dropna()
south_aipi = df_production[df_production['Region_Type']=='Global South']['AIPI'].dropna()

box_data = [north_aipi, south_aipi]
bp = ax10.boxplot(box_data, labels=['Global North', 'Global South'], patch_artist=True,
                  boxprops=dict(facecolor='#2E86AB', alpha=0.7),
                  medianprops=dict(color='red', linewidth=2))

bp['boxes'][1].set_facecolor('#A23B72')
ax10.set_ylabel('AI Preparedness Index', fontsize=11)
ax10.set_title('Box Plot: AIPI Distribution', fontsize=13, fontweight='bold')
ax10.grid(True, alpha=0.3, axis='y')

# ========== 11. STACKED BAR: Sector Composition ==========
ax11 = fig.add_subplot(gs[3, 1])
exposure_stack = df_production.dropna(subset=['Tradable_Sector_Exposure'])
x = np.arange(len(exposure_stack))

ax11.bar(x, exposure_stack['Tradable_Sector_Exposure'], label='Tradable', color='#06A77D')
ax11.bar(x, exposure_stack['Non_Tradable_Sector_Exposure'],
        bottom=exposure_stack['Tradable_Sector_Exposure'],
        label='Non-Tradable', color='#F77F00')
ax11.bar(x, exposure_stack['AI_Intensive_Sector_Exposure'],
        bottom=exposure_stack['Tradable_Sector_Exposure'] + exposure_stack['Non_Tradable_Sector_Exposure'],
        label='AI-Intensive', color='#D62828')

ax11.set_xticks(x)
ax11.set_xticklabels(exposure_stack['Region'], rotation=45, fontsize=9)
ax11.set_ylabel('Exposure Index', fontsize=11)
ax11.set_title('Stacked Bar: Sector Composition', fontsize=13, fontweight='bold')
ax11.legend()

# ========== 12. BUBBLE CHART: 3D Comparison ==========
ax12 = fig.add_subplot(gs[3, 2])
bubble_data = df_production.dropna(subset=['AIPI', 'AI_Value_Added_GDP', 'AI_Intensive_Sector_Exposure'])
colors_bubble = ['#2E86AB' if x == 'Global North' else '#A23B72' for x in bubble_data['Region_Type']]
sizes_bubble = bubble_data['AI_Intensive_Sector_Exposure'] * 500

ax12.scatter(bubble_data['AIPI'], bubble_data['AI_Value_Added_GDP'],
            s=sizes_bubble, c=colors_bubble, alpha=0.5, edgecolors='black', linewidth=1.5)

# Add labels
for idx, row in bubble_data.iterrows():
    ax12.annotate(row['Region'], (row['AIPI'], row['AI_Value_Added_GDP']),
                 fontsize=8, ha='center', va='center')

ax12.set_xlabel('AI Preparedness Index', fontsize=11)
ax12.set_ylabel('AI Value Added (% GDP)', fontsize=11)
ax12.set_title('Bubble Chart: Size = AI Exposure', fontsize=13, fontweight='bold')
ax12.grid(True, alpha=0.3)

plt.savefig('diverse_charts_analysis.png', dpi=300, bbox_inches='tight')
print("\n✓ Diverse visualizations saved as 'diverse_charts_analysis.png'")
plt.show()

print("\n=== CHART TYPES CREATED ===")
print("1. Line Chart - AIPI Trend")
print("2. Scatter Plot - AIPI vs Economic Impact")
print("3. Pie Chart - AIPI Distribution")
print("4. Area Chart - Stacked Sector Exposure")
print("5. Horizontal Bar Chart - Internet Penetration")
print("6. Scatter Plot - Internet vs Digital Payments")
print("7. Multi-Line Chart - Adoption Trends")
print("8. Grouped Bar Chart - AIPI vs AI Exposure")
print("9. Donut Chart - Internet User Share")
print("10. Box Plot - AIPI Distribution")
print("11. Stacked Bar Chart - Sector Composition")
print("12. Bubble Chart - 3D Comparison")