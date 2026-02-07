"""
Flow Diagram Generator for Google Sustainability Analytics Project
Creates a visual representation of the complete pipeline
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import numpy as np

def create_flow_diagram():
    """Create comprehensive flow diagram for the energy analytics project"""
    
    fig, ax = plt.subplots(1, 1, figsize=(20, 28))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 36)
    ax.axis('off')
    
    # Title with better styling
    title_box = Rectangle((1, 34), 12, 1.5, facecolor='#4285F4', edgecolor='black', linewidth=3)
    ax.add_patch(title_box)
    ax.text(7, 34.75, 'GOOGLE SUSTAINABILITY ANALYTICS', 
            ha='center', va='center', fontsize=24, fontweight='bold', color='white')
    
    ax.text(7, 33, 'Smart Building Energy Consumption Analysis Pipeline',
            ha='center', va='center', fontsize=16, style='italic', fontweight='bold')
    
    y_pos = 31
    
    # ========== PHASE 1: DATA COLLECTION ==========
    draw_phase_header(ax, 7, y_pos, 'PHASE 1: DATA COLLECTION', '#FBBC04', width=11)
    y_pos -= 2
    
    draw_box(ax, 7, y_pos, 'Synthetic Data Generation\n1000 Buildings × 30 Features', 
             '#FFF3CD', 14, width=8, height=1.5, fontweight='bold')
    y_pos -= 2.5
    
    draw_arrow(ax, 7, y_pos+0.8, 7, y_pos-0.5)
    y_pos -= 1.3
    
    # Feature categories - well-spaced 2x3 grid
    ax.text(7, y_pos+0.3, 'Feature Categories', ha='center', fontsize=13, fontweight='bold')
    y_pos -= 1
    
    draw_box(ax, 3.5, y_pos, 'Consumption (5)\n• Daily avg\n• Peak demand\n• Variability', 
             '#FFF9E6', 11, width=4, height=1.8)
    draw_box(ax, 7, y_pos, 'Time Patterns (7)\n• Day/night\n• Weekday/weekend\n• Peak hours', 
             '#FFF9E6', 11, width=4, height=1.8)
    draw_box(ax, 10.5, y_pos, 'Equipment (3)\n• HVAC loads\n• Lighting\n• Equipment', 
             '#FFF9E6', 11, width=4, height=1.8)
    y_pos -= 2.5
    
    draw_box(ax, 3.5, y_pos, 'Building (4)\n• Size & age\n• Occupancy\n• Type', 
             '#FFF9E6', 11, width=4, height=1.8)
    draw_box(ax, 7, y_pos, 'Temperature (5)\n• Cooling days\n• Heating days\n• Sensitivity', 
             '#FFF9E6', 11, width=4, height=1.8)
    draw_box(ax, 10.5, y_pos, 'Efficiency (4)\n• Power factor\n• Solar gen\n• Renewables', 
             '#FFF9E6', 11, width=4, height=1.8)
    y_pos -= 3
    
    draw_arrow(ax, 7, y_pos+0.8, 7, y_pos-0.5)
    y_pos -= 1.3
    
    # ========== PHASE 2: DATA PREPROCESSING ==========
    draw_phase_header(ax, 7, y_pos, 'PHASE 2: DATA PREPROCESSING', '#34A853', width=11)
    y_pos -= 2
    
    draw_box(ax, 4, y_pos, 'Data Quality Check\n✓ Missing: 0\n✓ Duplicates: None\n✓ Types: Valid', 
             '#D4EDDA', 12, width=4.5, height=1.8)
    draw_box(ax, 10, y_pos, 'Outlier Treatment\n• IQR Method\n• Winsorization\n• 1st-99th percentile', 
             '#D4EDDA', 12, width=4.5, height=1.8)
    y_pos -= 2.8
    
    draw_arrow(ax, 7, y_pos+0.8, 7, y_pos-0.5)
    y_pos -= 1.3
    
    draw_box(ax, 7, y_pos, 'Feature Scaling\nStandardScaler\nZ-score Normalization (μ=0, σ=1)', 
             '#C3E6CB', 14, width=7, height=1.8, fontweight='bold')
    y_pos -= 2.8
    
    draw_arrow(ax, 7, y_pos+0.8, 7, y_pos-0.5)
    y_pos -= 1.3
    
    # ========== PHASE 3: PCA ANALYSIS ==========
    draw_phase_header(ax, 7, y_pos, 'PHASE 3: DIMENSIONALITY REDUCTION (PCA)', '#EA4335', width=11)
    y_pos -= 2
    
    draw_box(ax, 3, y_pos, 'Variance\nAnalysis\n• Scree Plot\n• Cumulative %', 
             '#F8D7DA', 11, width=3.5, height=1.8)
    draw_box(ax, 7, y_pos, 'PCA Transform\n30 → 8-12 PCs\n90%+ Variance', 
             '#F5C6CB', 13, width=4, height=1.8, fontweight='bold')
    draw_box(ax, 11, y_pos, 'Component\nInterpretation\n• Loadings\n• Contributions', 
             '#F8D7DA', 11, width=3.5, height=1.8)
    y_pos -= 2.8
    
    draw_arrow(ax, 7, y_pos+0.8, 7, y_pos-0.5)
    y_pos -= 1.3
    
    draw_box(ax, 7, y_pos, 'Principal Components:\nPC1: Consumption Magnitude  |  PC2: Temporal Patterns\nPC3: Building Characteristics  |  PC4: Temperature Sensitivity', 
             '#FCE8E9', 11, width=9, height=1.5)
    y_pos -= 2.5
    
    draw_arrow(ax, 7, y_pos+0.8, 7, y_pos-0.5)
    y_pos -= 1.3
    
    # ========== PHASE 4: CLUSTERING ==========
    draw_phase_header(ax, 7, y_pos, 'PHASE 4: K-MEANS CLUSTERING', '#4285F4', width=11)
    y_pos -= 2
    
    ax.text(7, y_pos+0.3, 'Optimal K Selection Metrics', ha='center', fontsize=12, fontweight='bold')
    y_pos -= 1
    
    draw_box(ax, 3, y_pos, 'Elbow\nMethod\nInertia', '#D6EAF8', 11, width=3, height=1.5)
    draw_box(ax, 6.2, y_pos, 'Silhouette\nScore\nQuality', '#AED6F1', 12, width=3, height=1.5, fontweight='bold')
    draw_box(ax, 9.4, y_pos, 'Davies-\nBouldin\nSimilarity', '#D6EAF8', 11, width=3, height=1.5)
    draw_box(ax, 12.6, y_pos, 'Calinski-\nHarabasz\nVariance', '#D6EAF8', 11, width=2.4, height=1.5)
    y_pos -= 2.5
    
    draw_arrow(ax, 7, y_pos+0.8, 7, y_pos-0.5)
    y_pos -= 1.3
    
    draw_box(ax, 7, y_pos, 'Selected: k = 4 or 5\nBased on Multiple Metrics', 
             '#85C1E9', 14, width=7, height=1.5, fontweight='bold')
    y_pos -= 2.5
    
    draw_arrow(ax, 7, y_pos+0.8, 7, y_pos-0.5)
    y_pos -= 1.3
    
    # ========== PHASE 5: EVALUATION ==========
    draw_phase_header(ax, 7, y_pos, 'PHASE 5: PERFORMANCE EVALUATION', '#9C27B0', width=11)
    y_pos -= 2
    
    draw_box(ax, 3.5, y_pos, 'Silhouette Score\nCohesion &\nSeparation', 
             '#E8DAEF', 11, width=4, height=1.5)
    draw_box(ax, 7.5, y_pos, 'Davies-Bouldin\nInter-cluster\nSimilarity', 
             '#E8DAEF', 11, width=3.5, height=1.5)
    draw_box(ax, 11, y_pos, 'Visual\nInspection\n2D/3D Plots', 
             '#E8DAEF', 11, width=3.5, height=1.5)
    y_pos -= 2.5
    
    draw_arrow(ax, 7, y_pos+0.8, 7, y_pos-0.5)
    y_pos -= 1.3
    
    # ========== PHASE 6: INSIGHTS & RECOMMENDATIONS ==========
    draw_phase_header(ax, 7, y_pos, 'PHASE 6: INSIGHTS & RECOMMENDATIONS', '#9C27B0', width=11)
    y_pos -= 2
    
    ax.text(7, y_pos+0.3, 'Building Segments', ha='center', fontsize=12, fontweight='bold')
    y_pos -= 1
    
    # Cluster segments with proper spacing
    draw_box(ax, 2.5, y_pos, 'Cluster 0\nHigh Energy\nConsumers', '#FFF9C4', 11, width=3, height=1.6)
    draw_box(ax, 5.8, y_pos, 'Cluster 1\nEfficient\nLow Users', '#C5E1A5', 11, width=3, height=1.6)
    draw_box(ax, 9.1, y_pos, 'Cluster 2\nVariable\nLoad', '#FFCCBC', 11, width=3, height=1.6)
    draw_box(ax, 12.4, y_pos, 'Cluster 3\nPeak\nDemand', '#B39DDB', 11, width=2.6, height=1.6)
    y_pos -= 2.6
    
    draw_arrow(ax, 7, y_pos+0.8, 7, y_pos-0.5)
    y_pos -= 1.3
    
    # Recommendations title
    draw_box(ax, 7, y_pos, 'TARGETED EFFICIENCY STRATEGIES', 
             '#F3E5F5', 14, width=10, height=1, fontweight='bold')
    y_pos -= 1.8
    
    # Recommendations in clean 2x2 grid
    draw_box(ax, 4, y_pos, 'HVAC Optimization\n• Smart thermostats\n• Zoned control\n• Regular maintenance', 
             '#F3E5F5', 10, width=4.5, height=1.8)
    draw_box(ax, 10, y_pos, 'Peak Management\n• Load shifting\n• Energy storage\n• Demand response', 
             '#F3E5F5', 10, width=4.5, height=1.8)
    y_pos -= 2.5
    
    draw_box(ax, 4, y_pos, 'Lighting Upgrades\n• LED conversion\n• Occupancy sensors\n• Daylight harvesting', 
             '#F3E5F5', 10, width=4.5, height=1.8)
    draw_box(ax, 10, y_pos, 'Renewable Energy\n• Solar panels\n• Green agreements\n• Net metering', 
             '#F3E5F5', 10, width=4.5, height=1.8)
    y_pos -= 3
    
    # Final outputs
    draw_box(ax, 7, y_pos, 'DELIVERABLES\nCluster Profiles  •  Recommendations Report  •  Predictive Models', 
             '#FFFFFF', 14, width=10, height=1.5, edgecolor='#9C27B0', linewidth=3, fontweight='bold')
    
    plt.tight_layout()
    return fig

def draw_phase_header(ax, x, y, text, color, width=10):
    """Draw a phase header box"""
    box = Rectangle((x - width/2, y - 0.7), width, 1.4, 
                    facecolor=color, edgecolor='black', linewidth=3)
    ax.add_patch(box)
    ax.text(x, y, text, ha='center', va='center', 
            fontsize=17, fontweight='bold', color='white')

def draw_box(ax, x, y, text, color, fontsize, width=4, height=1, fontweight='normal', 
             edgecolor='black', linewidth=2, align='center'):
    """Draw a fancy box with text"""
    box = FancyBboxPatch((x - width/2, y - height/2), width, height,
                         boxstyle="round,pad=0.2", 
                         facecolor=color, edgecolor=edgecolor, linewidth=linewidth)
    ax.add_patch(box)
    
    ax.text(x, y, text, ha='center', va='center', fontsize=fontsize, 
            fontweight=fontweight, multialignment=align)

def draw_arrow(ax, x1, y1, x2, y2, style='->'):
    """Draw an arrow between two points"""
    arrow = FancyArrowPatch((x1, y1), (x2, y2),
                           arrowstyle=style, mutation_scale=30,
                           linewidth=2.5, color='black')
    ax.add_patch(arrow)

if __name__ == "__main__":
    import matplotlib
    matplotlib.use('Agg')  # Use non-interactive backend
    
    print("Generating flow diagram...")
    
    fig = create_flow_diagram()
    
    # Save diagram
    import os
    os.makedirs('../reports', exist_ok=True)
    
    fig.savefig('../reports/project_flow_diagram.png', dpi=300, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    print("✓ Saved flow diagram: reports/project_flow_diagram.png")
    
    plt.close(fig)
    
    print("\n✓ Flow diagram generation complete!")
