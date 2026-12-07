#!/usr/bin/env python3
"""One Perfect Dish entry.

Writes one Indonesian recipe to /output/entry.txt: Sate Lilit
Ayam from Bali, chicken and coconut pressed onto lemongrass,
with ingredients, amounts, timings, heat levels and doneness
cues a first-time home cook can follow.
Standard library only, no network, deterministic output.

Revision: the first candidate, Ayam Taliwang, lost two-order
duels against the strongest live Feed rivals, including two
rival Taliwang entries. Sate Lilit ranked first of the three
candidates in both judge duels. The R1-check duel against the
fresh field of about 2,000 entries then fixed the remaining
defects: a crack correction for dry mix, a sizzle test for
the matah oil, 70g portions that match the mix mass, an
honest 65 minute total, the matah oil heated during the
rest, and a coarse blend with water. A second duel round
against the six rivals that still beat that version added
a test-fry salt correction, a slump fix, matah sliced
during the chill, a mid-grill baste, doneness cues paired
with the 74C centre, and a bite-first closing line.
"""

from pathlib import Path

ENTRY = (
    "Sate Lilit Ayam Bali (serves 4, 65 min)\n"
    "500g chicken thigh mince; 100g grated coconut (80g "
    "desiccated soaked+squeezed); 60ml coconut milk; 1 egg "
    "yolk; 15 lemongrass.\n"
    "Base genep: 6 shallots, 4 garlic, 3 red chilli, 2cm ea "
    "turmeric/galangal/ginger/kencur, 2 lemongrass white, 4 "
    "candlenuts, 1 tsp ea shrimp paste/coriander/salt; 1 tbsp "
    "palm sugar.\n"
    "Matah: 5 shallots, 3 bird's-eye chilli, 1 lemongrass "
    "white, 2 lime leaves, thin-sliced; 2 tbsp coconut oil, 1 "
    "tsp lime juice, 1/2 tsp salt.\n"
    "Blend coarse+2 tbsp water; fry 1 tbsp oil 5 min deep "
    "orange. Cool 5; knead paste+chicken mix sticky. Fry 1 tsp; "
    "taste, fix salt/sugar 1/4 tsp. Chill 20; slice matah, "
    "trim+bruise 12 stalks 15cm.\n"
    "Wet hands: 70g, 9cm, sealed, no cracks (dry? +1 tsp milk; "
    "slumps? +10 chill). Grill med-high 8 min, turn q2, baste 1 "
    "tsp matah oil at 4: char-flecked, firm, juices clear, "
    "probe centre 74C. Rest 3; heat matah oil shimmering, pour: "
    "must sizzle. Serve with rice: eat off stalk, crisp edge, "
    "juicy middle, raw shallot heat."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1 to 1000 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
