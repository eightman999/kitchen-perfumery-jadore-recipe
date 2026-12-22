import os

TEXT = "My kitchen J'adore, 10 ml roll-on: BASE (mix first): vanilla sugar tincture 12 drops, cedar-bark tincture 6 drops, crushed blackberry 4 drops, ambrette-seed tincture 6 drops. HEART (add second): jasmine green-tea infusion 14 drops, rose water 12 drops, lily-of-the-valley syrup 4 drops, tuberose petal tincture 4 drops, freesia water 6 drops, orchid vanilla 4 drops, plum syrup 5 drops, violet-leaf tea 4 drops. TOP (add last): pear juice 8 drops, melon juice 5 drops, magnolia petal water 6 drops, peach nectar 6 drops, mandarin zest tincture 8 drops, bergamot zest tincture 8 drops; fill with 6 g perfumer's alcohol. Stir base to heart to top, never reverse. Macerate 14 days in a dark cupboard, shaking daily. Patch-test one drop inside your elbow, wait 24 hours, and stop if it itches."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
