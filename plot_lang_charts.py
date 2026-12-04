"""Generate one chart per language comparing tokenizer fertility & PCW.

Reads per-language, per-model metrics produced by evaluate_tokenizers()
(src/data/tokenizer-eval/results.json) and writes one PNG per language to charts/.

- fertility = mean tokens per word (lower = more efficient tokenizer)
- pcw       = proportion of words split into >=2 tokens (lower = fewer split words)
"""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

RESULTS = Path("src/data/tokenizer-eval/results.json")
OUT = Path("charts")


def main() -> None:
    results = json.loads(RESULTS.read_text())
    OUT.mkdir(parents=True, exist_ok=True)

    for lang, rows in results.items():
        rows = sorted(rows, key=lambda r: r["fertility"])
        models = [r["model"] for r in rows]
        fertility = [r["fertility"] for r in rows]
        pcw = [r["pcw"] for r in rows]

        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(max(10, len(models) * 0.4), 9), sharex=True)

        ax1.bar(models, fertility, color="steelblue")
        ax1.set_ylabel("Fertility\n(tokens / word)")
        ax1.set_title(f"{lang}: tokenizer comparison  ({len(models)} models, {rows[0]['words_count']:,} words)")
        ax1.grid(axis="y", alpha=0.3)

        ax2.bar(models, pcw, color="darkorange")
        ax2.set_ylabel("PCW\n(words split in >=2 tokens)")
        ax2.set_ylim(0, 1)
        ax2.grid(axis="y", alpha=0.3)

        for label in ax2.get_xticklabels():
            label.set_rotation(90)
            label.set_fontsize(7)

        fig.tight_layout()
        out = OUT / f"{lang}.png"
        fig.savefig(out, dpi=130)
        plt.close(fig)
        print(f"saved {out}")


if __name__ == "__main__":
    main()
