import os

ENTRY = """Inspired-by Black Opium (unofficial) - 30g beginner batch, ~35ml, 20% fragrance.
Weigh on a 0.1g kitchen scale into clean amber glass:
Base: vanilla absolute 1.5g, patchouli oil 0.5g, cedarwood oil 0.4g.
Heart: black coffee absolute/CO2 extract 1.2g, jasmine absolute 0.9g.
Top: orange blossom absolute 0.7g, pear accord 0.5g, pink pepper oil 0.3g.
Carrier: perfumer's alcohol (190-proof ethanol) 24.0g. Total 30.0g.
Method: add base, then heart, then top; stir with a glass rod. Add alcohol slowly, cap, shake 1 minute. Macerate 2 weeks cool and dark, shaking daily in week 1, then rest/cure 1 week. If cloudy, chill overnight and filter through a coffee filter into a 50ml spray bottle.
Safety: use skin-safe, IFRA-compliant materials within supplier limits. Patch-test on the inner elbow for 24 hours; avoid broken skin and eyes, keep from children and flame, never ingest, stop if irritation occurs."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
