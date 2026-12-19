from pathlib import Path

ENTRY = """Black Opium inspired beginner perfume (not the real formula), 30.0g total, about 35ml, 17% scent.
Weigh on a 0.1g kitchen scale:
24.9g perfumer's alcohol (96% cosmetic ethanol)
1.2g black coffee CO2 extract
1.2g vanilla absolute
0.6g jasmine absolute
0.5g orange blossom absolute
0.1g isoamyl acetate (pear ester)
0.3g pink pepper CO2 extract
0.6g patchouli oil
0.6g cedarwood oil
Method: alcohol into a clean glass bottle first. Add thick coffee, vanilla, jasmine and orange blossom; cap, swirl, stand in lukewarm water 10 min if needed to dissolve. Add patchouli, cedarwood, pink pepper, then isoamyl acetate last. Cap, shake gently, label with date.
Macerate 3 weeks dark and cool, shaking daily in week 1, then cure 1 week undisturbed. If sediment forms, filter once through a plain coffee filter into a spray bottle.
Patch test: 1 spray on inner elbow, wait 24h; do not use if red, itchy or burning. Flammable. Keep from flame, eyes, children and broken skin; stop if irritation occurs."""

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
