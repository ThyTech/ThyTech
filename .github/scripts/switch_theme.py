from pathlib import Path
import sys

README_PATH = Path(__file__).resolve().parents[2] / "README.md"

THEME_PAIRS = [
    (
        "./assets/header-light.svg",
        "./assets/header-dark.svg",
    ),
    (
        "color=047857",
        "color=34D399",
    ),
    (
        "&theme=light",
        "&theme=dark",
    ),
    (
        "bg_color=FFFFFF&title_color=047857&text_color=0F1424&icon_color=047857&border_color=DDE2EC",
        "bg_color=0D1117&title_color=34D399&text_color=C9D1D9&icon_color=34D399&border_color=30363D",
    ),
    (
        "background=FFFFFF&border=DDE2EC&stroke=DDE2EC&ring=047857&fire=047857&currStreakNum=0F1424&sideNums=0F1424&currStreakLabel=047857&sideLabels=545C72&dates=545C72",
        "background=0D1117&border=30363D&stroke=30363D&ring=34D399&fire=34D399&currStreakNum=EEF2F8&sideNums=EEF2F8&currStreakLabel=34D399&sideLabels=8B949E&dates=8B949E",
    ),
]


def main() -> None:
    if len(sys.argv) != 2 or sys.argv[1] not in ("light", "dark"):
        raise SystemExit("Usage: switch_theme.py <light|dark>")

    mode = sys.argv[1]
    content = README_PATH.read_text(encoding="utf-8")

    for light_val, dark_val in THEME_PAIRS:
        if mode == "light":
            content = content.replace(dark_val, light_val)
        else:
            content = content.replace(light_val, dark_val)

    README_PATH.write_text(content, encoding="utf-8")
    print(f"Switched README.md theme to: {mode}")


if __name__ == "__main__":
    main()
