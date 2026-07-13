def Comp_figure(self, DB, perf, x_label, y_label, colors, bar_width):
    import os
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    from termcolor import colored

    n_models = perf.shape[0]
    n_percentage = perf.shape[1]

    Models = self.models[:n_models]
    Percentages = [40, 50, 60, 70, 80, 90][:n_percentage]

    colors = sns.color_palette("viridis", n_models)
    sns.set_theme(style="whitegrid")

    df = pd.DataFrame(perf, columns=Percentages)
    df.index = Models

    print(colored(f'Comp_Analysis Radial Graph values for {DB} of {y_label} saved as CSV', 'yellow'))

    ###########################################################
    # Polar Figure
    ###########################################################

    fig = plt.figure(figsize=(10, 10))
    ax = plt.subplot(111, polar=True)

    ###########################################################
    # Angles
    ###########################################################

    angles = np.linspace(0, 2 * np.pi, n_percentage, endpoint=False)
    angles = np.concatenate((angles, [angles[0]]))

    ###########################################################
    # Plot every model
    ###########################################################

    for i in range(n_models):
        values = perf[i].tolist()
        values.append(values[0])

        ax.plot(
            angles,
            values,
            linewidth=3,
            marker='o',
            markersize=7,
            color=colors[i],
            label=Models[i]
        )

        ax.fill(
            angles,
            values,
            color=colors[i],
            alpha=0.08
        )

    ###########################################################
    # Axis Labels
    ###########################################################

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(
        Percentages,
        fontsize=16,
        fontweight="bold",
        fontname="Times New Roman"
    )

    ax.set_ylabel(
        y_label,
        fontsize=18,
        fontweight='bold',
        fontname="Times New Roman",
        labelpad=30
    )

    ###########################################################
    # Grid Style
    ###########################################################

    ax.grid(
        color="gray",
        linestyle="--",
        linewidth=0.8,
        alpha=0.6
    )

    ax.spines['polar'].set_linewidth(2)

    ###########################################################
    # Radial Tick Labels
    ###########################################################

    ax.tick_params(axis='y', labelsize=14)

    ###########################################################
    # Title
    ###########################################################

    plt.title(
        y_label,
        fontsize=22,
        fontweight='bold',
        fontname="Times New Roman",
        pad=25
    )

    ###########################################################
    # Legend
    ###########################################################

    legend_properties = {
        "weight": "bold",
        "size": 16,
        "family": "Times New Roman"
    }

    plt.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.08),
        ncol=2,
        prop=legend_properties,
        frameon=True,
        fancybox=True
    )

    plt.tight_layout()

    ###########################################################
    # Save
    ###########################################################

    if self.save:
        os.makedirs(
            f"Results/{DB}/Comparative_Analysis/Radial",
            exist_ok=True
        )

        df.to_csv(
            f"Results/{DB}/Comparative_Analysis/Radial/{y_label}_Graph.csv"
        )

        plt.savefig(
            f"Results/{DB}/Comparative_Analysis/Radial/{y_label}_Graph.png",
            dpi=600,
            bbox_inches="tight"
        )

        print(colored(f'Comp_Analysis Radial Graph Image for {DB} of {y_label} saved', 'green'))

    if self.show:
        plt.show()

    plt.close()