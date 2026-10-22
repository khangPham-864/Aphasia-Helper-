from pathlib import Path

import pyaesthetics


TESTS_DIR = Path(__file__).resolve().parent
EVIDENCE_DIR = TESTS_DIR / "evidence"

DATASETS = ["A1", "B1", "C1", "D1", "E1"]
VARIANTS = ["original", "L1", "L2", "L3"]


def analyse_screenshot(image_path):
    """Run complete pyaesthetics analysis on one webpage screenshot."""
    return pyaesthetics.analysis.analyze_image(
        str(image_path),
        method="complete",
    )


def format_number(value, decimals=4):
    """Format numeric results consistently."""
    try:
        return f"{float(value):.{decimals}f}"
    except (TypeError, ValueError):
        return "N/A"


def main():
    successful = 0
    total = len(DATASETS) * len(VARIANTS)

    print("\nVISUAL METRICS RESULTS")
    print("=" * 120)

    print(
        f"{'Dataset':<8}"
        f"{'Version':<10}"
        f"{'VC Quad':<12}"
        f"{'VC Gradient':<14}"
        f"{'Symmetry':<12}"
        f"{'Text/Image':<12}"
        f"{'Contrast':<12}"
        f"{'Saturation':<12}"
        f"{'Line Ratio':<12}"
        f"{'Images':<10}"
    )

    print("-" * 120)

    for dataset in DATASETS:
        for variant in VARIANTS:
            image_path = (
                EVIDENCE_DIR
                / dataset
                / f"{dataset}-{variant}.png"
            )

            if not image_path.exists():
                print(
                    f"{dataset:<8}"
                    f"{variant:<10}"
                    f"ERROR: screenshot not found"
                )
                continue

            try:
                results = analyse_screenshot(image_path)

                vc_quad = results.get("VC_quadTree")
                vc_gradient = results.get("VC_gradient")
                symmetry = results.get("Symmetry_QTD")
                text_image = results.get("text2image_ratio")
                contrast = results.get("contrast_rms")
                saturation = results.get("saturation")
                line_ratio = results.get("linesRatio")
                images = results.get("Number_of_Images")

                print(
                    f"{dataset:<8}"
                    f"{variant:<10}"
                    f"{format_number(vc_quad):<12}"
                    f"{format_number(vc_gradient):<14}"
                    f"{format_number(symmetry):<12}"
                    f"{format_number(text_image):<12}"
                    f"{format_number(contrast):<12}"
                    f"{format_number(saturation):<12}"
                    f"{format_number(line_ratio):<12}"
                    f"{str(images):<10}"
                )

                successful += 1

            except Exception as error:
                print(
                    f"{dataset:<8}"
                    f"{variant:<10}"
                    f"ERROR: {type(error).__name__}: {error}"
                )

    print("=" * 120)
    print(
        f"Screenshots successfully analysed: "
        f"{successful}/{total}"
    )


if __name__ == "__main__":
    main()