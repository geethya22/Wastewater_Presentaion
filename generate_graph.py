import matplotlib.pyplot as plt
import numpy as np

# Data
sources = ['River Source (A)', 'Groundwater (B)', 'Urban Lake (C)']
wqi_values = [18, 42, 85]
colors = ['green', 'yellowgreen', 'orange']

plt.figure(figsize=(10, 6))
bars = plt.bar(sources, wqi_values, color=colors, edgecolor='black', width=0.6)

# Threshold lines
plt.axhline(y=25, color='green', linestyle='--', alpha=0.5, label='Excellent (0-25)')
plt.axhline(y=50, color='yellowgreen', linestyle='--', alpha=0.5, label='Good (26-50)')
plt.axhline(y=75, color='orange', linestyle='--', alpha=0.5, label='Poor (51-75)')
plt.axhline(y=100, color='red', linestyle='--', alpha=0.5, label='Very Poor (76-100)')

# Labels and title
plt.ylabel('Water Quality Index (WQI) Value', fontsize=12)
plt.title('Comparison of Water Quality Index across Different Sources', fontsize=14, fontweight='bold')
plt.ylim(0, 110)

# Add values on top of bars
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 2, yval, ha='center', va='bottom', fontweight='bold')

plt.legend(loc='upper left', bbox_to_anchor=(1, 1))
plt.tight_layout()

plt.savefig('wqi_graph.png', dpi=300)
print("Graph saved as wqi_graph.png")
