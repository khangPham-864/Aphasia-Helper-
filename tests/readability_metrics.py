from pathlib import Path
import re

from bs4 import BeautifulSoup, Comment
import textstat


# Project paths
TESTS_DIR = Path(__file__).resolve().parent
EVIDENCE_DIR = TESTS_DIR / "evidence"

DATASETS = ["A1", "B1", "C1", "D1", "E1"]

VERSIONS = [
    ("Original", "original"),
    ("Level 1", "L1"),
    ("Level 2", "L2"),
    ("Level 3", "L3"),
]


def extract_visible_text(html_path):
    """Extract readable webpage text while preserving content-block boundaries."""

    html = html_path.read_text(encoding="utf-8", errors="ignore")
    soup = BeautifulSoup(html, "html.parser")

    # Remove content that is not normally read by the user.
    for tag in soup([
        "script",
        "style",
        "noscript",
        "template",
        "svg",
        "canvas",
    ]):
        tag.decompose()

    # Remove HTML comments.
    for comment in soup.find_all(string=lambda text: isinstance(text, Comment)):
        comment.extract()

    # Read meaningful visible text blocks separately.
    block_tags = [
        "p",
        "li",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "td",
        "th",
        "button",
        "label",
        "legend",
    ]

    blocks = []

    for tag in soup.find_all(block_tags):
        text = tag.get_text(" ", strip=True)
        text = re.sub(r"\s+", " ", text).strip()

        if not text:
            continue

        if text[-1] not in ".!?":
            text += "."

        blocks.append(text)

    return " ".join(blocks)


def calculate_metrics(text):
    """Calculate readability metrics for extracted webpage text."""

    word_count = textstat.lexicon_count(text, removepunct=True)
    sentence_count = textstat.sentence_count(text)

    if sentence_count > 0:
        average_sentence_length = word_count / sentence_count
    else:
        average_sentence_length = 0.0

    fkgl = textstat.flesch_kincaid_grade(text)

    return {
        "FKGL": fkgl,
        "ASL": average_sentence_length,
        "Words": word_count,
        "Sentences": sentence_count,
    }


def get_html_path(dataset, version_code):
    """Return the expected evidence HTML path."""

    dataset_dir = EVIDENCE_DIR / dataset

    if version_code == "original":
        filename = f"{dataset}-original.html"
    else:
        filename = f"{dataset}-{version_code}.html"

    return dataset_dir / filename


def main():
    print()
    print("DECO3801 Readability Metrics")
    print("=" * 78)

    total_samples = 0

    for dataset in DATASETS:
        print()
        print(f"Dataset: {dataset}")
        print("-" * 78)

        for version_name, version_code in VERSIONS:
            html_path = get_html_path(dataset, version_code)

            if not html_path.exists():
                print(f"{version_name:<10} ERROR: File not found: {html_path}")
                continue

            text = extract_visible_text(html_path)
            metrics = calculate_metrics(text)

            print(
                f"{version_name:<10} "
                f"FKGL={metrics['FKGL']:>6.2f} | "
                f"ASL={metrics['ASL']:>6.2f} | "
                f"Words={metrics['Words']:>6} | "
                f"Sentences={metrics['Sentences']:>5}"
            )

            total_samples += 1

    print()
    print("=" * 78)
    print(f"Samples successfully measured: {total_samples}/20")


if __name__ == "__main__":
    main()