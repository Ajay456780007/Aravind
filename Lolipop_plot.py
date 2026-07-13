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

    percntage = [40, 50, 60, 70, 80, 90]
    Percentages = percntage[:n_percentage]

    colors = sns.color_palette("viridis", n_models)
    sns.set_theme(style="whitegrid", palette="deep")

    x = np.arange(len(Percentages))

    df = pd.DataFrame(perf, columns=Percentages)
    df.index = Models

    print(colored(f'Comp_Analysis Lollipop Graph values for {DB} of {y_label} saved as CSV', 'yellow'))

    plt.figure(figsize=(10, 6))

    # ==========================
    # Lollipop Plot
    # ==========================
    for i in range(n_models):
        gap = 1.2

        xpos = x + i * bar_width * gap

        # Vertical Stem
        plt.vlines(
            xpos,
            ymin=0,
            ymax=perf[i],
            colors=colors[i],
            linewidth=2.5,
            alpha=0.9
        )

        # Circle Marker
        plt.scatter(
            xpos,
            perf[i],
            s=120,
            color=colors[i],
            edgecolors='black',
            linewidths=0.8,
            label=Models[i],
            zorder=3
        )

    center_shift = (n_models * bar_width) / 2 - bar_width / 2

    plt.xticks(
        x + center_shift,
        Percentages,
        fontweight="bold",
        fontsize=17,
        fontname="Times New Roman"
    )

    plt.xlabel(
        x_label,
        weight="bold",
        fontsize=19,
        fontname="Times New Roman"
    )

    plt.ylabel(
        y_label,
        weight="bold",
        fontsize=19,
        fontname="Times New Roman"
    )

    plt.yticks(
        fontweight="bold",
        fontsize=17,
        fontname="Times New Roman"
    )

    legend_properties = {
        'weight': 'bold',
        'size': 25,
        'family': 'Times New Roman'
    }

    plt.legend(
        loc="lower center",
        prop=legend_properties,
        ncol=2
    )

    plt.tight_layout()

    if self.save:
        os.makedirs(f"Results/{DB}/Comparative_Analysis/Lollipop", exist_ok=True)

        df.to_csv(
            f"Results/{DB}/Comparative_Analysis/Lollipop/{y_label}_Graph.csv"
        )

        plt.savefig(
            f"Results/{DB}/Comparative_Analysis/Lollipop/{y_label}_Graph.png",
            dpi=600,
            bbox_inches='tight'
        )

        print(colored(f'Comp_Analysis Lollipop Graph Image for {DB} of {y_label} saved', 'green'))

    if self.show:
        plt.show()

    plt.clf()
    plt.close()