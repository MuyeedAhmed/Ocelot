import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

def plot_ap():

    # # AP ND
    points = [[26843543.5, -0.66128], [-26843548.08666, -1], [-2, -46494386]]

    plt.figure(figsize=(5, 2.5))

    plt.scatter(26843543.5, -0.66128, color='darkblue',edgecolor="black", s=50)
    plt.scatter(-26843548.08666, -1, color='orange',edgecolor="black", s=50)
    plt.scatter(-2, -46494386, color='#ffffe0',edgecolor="black", s=50)

    # plt.scatter(26843543.5, -0.66128, color='darkblue', s=50)
    # plt.scatter(-26843548.08666, -1, color='yellow', s=50)
    # plt.scatter(-2, -46494386, color='lightgreen', s=50)

    plt.text(0, -45494386, "Cluster 1", fontsize=16, ha='center', va='bottom')
    plt.text(24843543.5, -2000000, "Cluster 2", fontsize=16, ha='center',va='top')
    plt.text(-24843548.08666, -2000000, "Cluster 3", fontsize=16, ha='center', va='top')

    # plt.xlabel('X-axis', fontsize=16)
    # plt.ylabel('Y-axis', fontsize=16)
    plt.grid(False)
    plt.xticks(fontsize=16)
    plt.yticks(fontsize=16)
    plt.xlim([-4e7,4e7])
    plt.ylim([-5e7,1e7])
    plt.savefig("/Users/muyeedahmed/Desktop/Gitcode/Trace_ND_Source/Figures/Examples/AP_ND_1_icse.pdf", bbox_inches='tight')

    # plt.show()

    plt.figure(figsize=(5, 2.5))

    plt.scatter(26843543.5, -0.66128, color='darkblue', edgecolor="black", s=50)
    plt.scatter(-26843548.08666, -1, color='darkblue', edgecolor="black", s=50)
    plt.scatter(-2, -46494386, color='#ffffe0', edgecolor="black", s=50)

    plt.text(0, -2500000, "Cluster 2", fontsize=16, ha='center', va='bottom')
    plt.text(0, -45494386, "Cluster 1", fontsize=16, ha='center', va='bottom')
    ellipse = Ellipse((-2.29333, -0.83064), 64424509, 12000000, edgecolor='blue', facecolor='none', linewidth=1)
    plt.gca().add_patch(ellipse)

    # plt.xlabel('X-axis', fontsize=16)
    # plt.ylabel('Y-axis', fontsize=16)
    plt.grid(False)
    plt.xticks(fontsize=16)
    plt.yticks(fontsize=16)
    plt.xlim([-4e7,4e7])
    plt.ylim([-5e7,1e7])
    plt.savefig("/Users/muyeedahmed/Desktop/Gitcode/Trace_ND_Source/Figures/Examples/AP_ND_2_icse.pdf", bbox_inches='tight')

    # plt.show()


def plot_hac():

    # [['1' '0']
    #  ['0.125' '0.5']
    #  ['-0.5' '-0.5']
    #  ['-1' '0.875']
    #  ['0.5' '2']]
    plt.figure(figsize=(5, 2.5))

    plt.scatter(1, 0, color='darkblue',edgecolor="black", s=50)
    plt.scatter(0.125, 0.5, color='darkblue',edgecolor="black", s=50)
    plt.scatter(-0.5, -0.5, color='darkblue',edgecolor="black", s=50)
    plt.scatter(-1, 0.875, color='orange',edgecolor="black", s=50)
    plt.scatter(0.5, 2, color='#ffffe0',edgecolor="black", s=50)

    plt.text(0.2, -0.2, "Cluster 1", fontsize=16, ha='center', va='bottom')
    plt.text(-1, 0.8, "Cluster 2", fontsize=16, ha='left',va='top')
    plt.text(0.5, 1.9, "Cluster 3", fontsize=16, ha='center', va='top')

    ellipse_all = Ellipse((0.25, 0), 2.2, 1.4, angle=40, edgecolor='darkblue', facecolor='none', linewidth=2)
    plt.gca().add_patch(ellipse_all)

    # plt.xlabel('X-axis', fontsize=16)
    # plt.ylabel('Y-axis', fontsize=16)
    plt.grid(False)
    plt.xticks(fontsize=16)
    plt.yticks(fontsize=16)
    plt.xlim([-1.25,1.25])
    plt.ylim([-1.1, 2.1])
    plt.savefig("/Users/muyeedahmed/Desktop/Gitcode/Trace_ND_Source/Figures/Examples/HAC_IC_Single_icse.pdf", bbox_inches='tight')

    # plt.show()

    plt.figure(figsize=(5, 2.5))

    plt.scatter(1, 0, color='darkblue',edgecolor="black", s=50)
    plt.scatter(0.125, 0.5, color='darkblue',edgecolor="black", s=50)
    plt.scatter(-0.5, -0.5, color='orange',edgecolor="black", s=50)
    plt.scatter(-1, 0.875, color='orange',edgecolor="black", s=50)
    plt.scatter(0.5, 2, color='#ffffe0',edgecolor="black", s=50)

    plt.text(0.5, 0.15, "Cluster 1", fontsize=16, ha='center', va='bottom')
    plt.text(-.75, 0.2, "Cluster\n2", fontsize=16, ha='center',va='top')
    plt.text(0.5, 1.9, "Cluster 3", fontsize=16, ha='center', va='top')

    ellipse_all = Ellipse((0.5625, 0.25), 1.5, 0.75, angle=-30, edgecolor='darkblue', facecolor='none', linewidth=2)
    plt.gca().add_patch(ellipse_all)
    
    ellipse_all = Ellipse((-0.75, 0.1875), 1.8, 0.7, angle=-70, edgecolor='orange', facecolor='none', linewidth=2)
    plt.gca().add_patch(ellipse_all)

    # plt.xlabel('X-axis', fontsize=16)
    # plt.ylabel('Y-axis', fontsize=16)
    plt.grid(False)
    plt.xticks(fontsize=16)
    plt.yticks(fontsize=16)
    plt.xlim([-1.25,1.25])
    plt.ylim([-1.1, 2.1])
    plt.savefig("/Users/muyeedahmed/Desktop/Gitcode/Trace_ND_Source/Figures/Examples/HAC_IC_Ward_icse.pdf", bbox_inches='tight')

    # plt.show()
plot_hac()
plot_ap()