import os

TEXT = "Kitchen J'adore-style perfume, 10 ml: base - vanilla extract 1 g, cedar shavings tincture 0.5 g, blackberry juice 0.3 g, musk ambrette seed tincture 0.5 g. Heart: jasmine tea infusion 1 g, rose water 1 g, plum syrup 0.3 g. Top: pear juice 0.5 g, peach nectar 0.4 g, mandarin zest tincture 0.5 g, bergamot zest tincture 0.5 g, in 5 g perfumer's alcohol. Mix base first, add heart, then top, shake gently. Macerate 2 weeks in the dark, shaking daily. Patch-test a drop inside your elbow and wait 24 hours before wearing."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
