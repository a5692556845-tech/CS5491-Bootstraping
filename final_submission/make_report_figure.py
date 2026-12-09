"""Create a compact report figure at its final physical width with 12 pt TNR."""
from pathlib import Path
import csv

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parent


def main():
    fonts = ROOT / 'fonts'
    if not all((fonts / name).is_file() for name in ('times.ttf', 'timesbd.ttf', 'timesi.ttf')):
        fonts = Path('C:/Windows/Fonts')
    for name in ('times.ttf', 'timesbd.ttf', 'timesi.ttf'):
        font_manager.fontManager.addfont(str(fonts / name))
    family = font_manager.FontProperties(fname=str(fonts / 'times.ttf')).get_name()
    plt.rcParams.update({'font.family': family, 'font.size': 12,
                         'axes.labelsize': 12, 'xtick.labelsize': 12,
                         'ytick.labelsize': 12, 'legend.fontsize': 12,
                         'axes.spines.top': False, 'axes.spines.right': False})
    rows = []
    for name in ('summary.csv', 'summary_combined.csv'):
        with (ROOT / 'results' / name).open(encoding='utf-8-sig') as f:
            rows.extend(csv.DictReader(f))
    # A4 width minus two 25 mm margins; do not scale font sizes when embedding.
    fig, ax = plt.subplots(figsize=((210 - 50) / 25.4, 2.45))
    for block, label, color, marker in [('mlp', 'MLP', '#087F8C', 'o'),
                                        ('attn', 'Attention', '#C66520', 's'),
                                        ('combined', 'Connected', '#375A9E', '^')]:
        data = sorted((r for r in rows if r['block'] == block), key=lambda r: int(r['l_init']))
        x = [int(r['l_init']) for r in data]
        y = [float(r['latency_ms']) / 1000 for r in data]
        baseline = [float(r['baseline_ms']) / 1000 for r in data]
        ax.step(x, baseline, where='post', color=color, ls='--', lw=1.2)
        ax.step(x, y, where='post', color=color, lw=1.4, label=label)
        ax.plot(x, y, marker, color=color, ms=3)
    ax.set(xlabel='Input level L_init', ylabel='Estimated latency (s)',
           xlim=(-.2, 14.2), ylim=(18, 86), xticks=[0, 3, 6, 9, 12, 14], yticks=[20, 40, 60, 80])
    ax.grid(axis='y', alpha=.18)
    ax.legend(loc='upper center', ncol=3, frameon=False, bbox_to_anchor=(.5, 1.32),
              handlelength=1.5, columnspacing=1.3)
    fig.subplots_adjust(left=.14, right=.98, bottom=.26, top=.81)
    for ext in ('png', 'svg'):
        fig.savefig(ROOT / 'figures' / ('report_latency.' + ext), dpi=240, facecolor='white')
    plt.close(fig)


if __name__ == '__main__':
    main()
