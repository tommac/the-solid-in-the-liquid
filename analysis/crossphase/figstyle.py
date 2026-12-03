"""Shared figure styling for the cross-phase paper: two themes, categorical slots 1-3 of the reference palette
(validated for colour-vision deficiency on both surfaces with the dataviz validator)."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

THEMES = {
    "light": dict(SURF="#fcfcfb", INK="#0b0b0b", INK2="#52514e", GRID="#e4e3df", EDGE="#c9c8c3", BAND="#ecebe7", LINK="#d5d4cf",
                  C1="#2a78d6", C2="#eb6834", C3="#1baf7a", NEUT="#8a8984"),
    "dark": dict(SURF="#1a1a19", INK="#f0efec", INK2="#c3c2b7", GRID="#30302d", EDGE="#4b4b46", BAND="#2b2b28", LINK="#484843",
                 C1="#3987e5", C2="#d95926", C3="#199e70", NEUT="#8f8e86"),
}


class Style:
    def __init__(self, name):
        self.name = name
        self.suffix = "" if name == "light" else "_dark"
        for k, v in THEMES[name].items():
            setattr(self, k, v)
        plt.rcParams.update({
            "figure.facecolor": self.SURF, "axes.facecolor": self.SURF, "savefig.facecolor": self.SURF,
            "font.family": "sans-serif", "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
            "font.size": 8.5, "axes.edgecolor": self.EDGE, "axes.linewidth": 0.6, "axes.labelcolor": self.INK2,
            "xtick.color": self.INK2, "ytick.color": self.INK2, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
            "axes.grid": True, "grid.color": self.GRID, "grid.linewidth": 0.6, "axes.spines.top": False,
            "axes.spines.right": False, "axes.titlesize": 9, "axes.titleweight": "bold", "axes.titlecolor": self.INK,
            "legend.frameon": False, "legend.fontsize": 8, "text.color": self.INK, "savefig.dpi": 220,
        })

    def save(self, fig, outdir, name):
        fig.savefig(f"{outdir}/{name}{self.suffix}.png", bbox_inches="tight")
        if not self.suffix:
            fig.savefig(f"{outdir}/{name}.svg", bbox_inches="tight")
        plt.close(fig)
        print("wrote", name + self.suffix)
