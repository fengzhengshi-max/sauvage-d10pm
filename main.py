"""Sauvage at Home: one DIY recipe.

Writes an original inspired-by Sauvage-style fragrance formula to
/output/entry.txt (or $ENTRY_OUTPUT). Python 3 stdlib only, no network.
"""

import os

ENTRY = (
    "Sauvage-inspired at-home EDP (original inspired-by formula, "
    "not the commercial scent).\n\n"
    "Concentrate (makes 10 mL): Calabrian bergamot oil 20 drops; "
    "lavender oil 14 drops; Sichuan pepper oil 6 drops; "
    "star anise oil 4 drops; ambroxan 0.3 g; vanilla absolute 8 drops.\n\n"
    "Mix in this order: dissolve the ambroxan and vanilla in 8 mL "
    "perfumer's alcohol first, then add lavender, star anise and "
    "Sichuan pepper, then bergamot last so the fresh top stays bright. "
    "Seal in a dark glass bottle and macerate 3 weeks in a cool dark "
    "place, shaking gently every few days.\n\n"
    "Dilute to EDP: top up with perfumer's alcohol to 50 mL total, "
    "about 20% fragrance. "
    "Rest 2 more days, then filter if cloudy.\n\n"
    "Safety: patch-test one drop on your inner arm and wait 24 hours "
    "before wearing; bergamot is phototoxic, so keep it off "
    "sun-exposed skin. Alcohol is flammable: keep away from flames, "
    "sparks and hot surfaces, mix in a ventilated room, and store the "
    "bottle upright, sealed, away from heat and light."
)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
