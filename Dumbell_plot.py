def Comp_figure(self, DB, perf, x_label, y_label, colors, bar_width):
    import os
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    from termcolor import colored

    n_models = perf.shape[0]
    n_percentage = perf.shape[1]

    Model = self.models
    Models = Model[:n_models]

    Percentages = [40, 50, 60, 70, 80, 90][:n_percentage]

    colors = sns.color_palette("viridis", n_models)
    sns.set_theme(style="whitegrid")

    df = pd.DataFrame(perf, columns=Percentages)
    df.index = Models

    print(colored(f'Comp_Analysis Dumbbell Graph values for {DB} of {y_label} saved as CSV', 'yellow'))

    plt.figure(figsize=(10, 6))

    ############################################################
    # PARAMETERS
    ############################################################

    gap = 0.55  # gap between models
    group_gap = 1.6  # gap between percentage groups

    ############################################################

    group_centers = []

    for j in range(n_percentage):

        base = j * (n_models * gap + group_gap)

        xpos = []

        for i in range(n_models):
            xpos.append(base + i * gap)

        group_centers.append(np.mean(xpos))

        ########################################################
        # Connector Line
        ########################################################

        plt.plot(
            xpos,
            perf[:, j],
            color="lightgray",
            linewidth=2,
            zorder=1
        )

        ########################################################
        # Scatter Points
        ########################################################

        for i in range(n_models):

            if j == 0:
                plt.scatter(
                    xpos[i],
                    perf[i, j],
                    s=150,
                    color=colors[i],
                    edgecolor="black",
                    linewidth=0.8,
                    label=Models[i],
                    zorder=3
                )
            else:
                plt.scatter(
                    xpos[i],
                    perf[i, j],
                    s=150,
                    color=colors[i],
                    edgecolor="black",
                    linewidth=0.8,
                    zorder=3
                )

    ############################################################
    # Axes
    ############################################################

    plt.xticks(
        group_centers,
        Percentages,
        fontsize=17,
        fontweight='bold',
        fontname='Times New Roman'
    )

    plt.yticks(
        fontsize=17,
        fontweight='bold',
        fontname='Times New Roman'
    )

    plt.xlabel(
        x_label,
        fontsize=19,
        fontweight='bold',
        fontname='Times New Roman'
    )

    plt.ylabel(
        y_label,
        fontsize=19,
        fontweight='bold',
        fontname='Times New Roman'
    )

    ############################################################
    # Legend
    ############################################################

    legend_properties = {
        "weight": "bold",
        "size": 18,
        "family": "Times New Roman"
    }

    plt.legend(
        loc="upper center",  # 1. Change to "upper center" so the top of the legend anchors to the point
        bbox_to_anchor=(0.5, -0.15),  # 2. Use a negative Y-value to push it below the plot area
        ncol=2,
        frameon=True,
        fancybox=True,
        shadow=False,
        prop=legend_properties
    )

    plt.tight_layout()

    ############################################################
    # Save
    ############################################################

    if self.save:
        os.makedirs(
            f"Results/{DB}/Comparative_Analysis/Dumbbell",
            exist_ok=True
        )

        df.to_csv(
            f"Results/{DB}/Comparative_Analysis/Dumbbell/{y_label}_Graph.csv"
        )

        plt.savefig(
            f"Results/{DB}/Comparative_Analysis/Dumbbell/{y_label}_Graph.png",
            dpi=600,
            bbox_inches="tight"
        )

        print(colored(f'Comp_Analysis Dumbbell Graph Image for {DB} of {y_label} saved', 'green'))

    if self.show:
        plt.show()

    plt.close()