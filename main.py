#!/usr/bin/env python3
"""One Perfect Dish entry.

Writes one Indonesian recipe to /output/entry.txt: Ayam Taliwang
from Lombok, with ingredients, amounts, timings, heat levels and
doneness cues a first-time home cook can follow.
Standard library only, no network, deterministic output.
"""

from pathlib import Path

ENTRY = (
    "Ayam Taliwang Lombok (serves 4, 70 minutes)\n"
    "Smoky chicken lacquered in Lombok chilli, kencur and shrimp paste: "
    "sweet heat, smoke, lime.\n"
    "1 chicken, 900g, butterflied flat; 1 tsp salt; 1 tbsp lime juice; "
    "2 tbsp oil; 150ml water; 1 tbsp palm sugar.\n"
    "Sambal: 8 shallots, 5 garlic cloves, 6 red chillies, 8 bird's-eye "
    "chillies, 2cm kencur (aromatic ginger), 1 tomato (100g), "
    "3 candlenuts, 1 tsp toasted shrimp paste, 1.5 tsp salt.\n"
    "Rub chicken with salt and lime; rest 15 minutes. Blend sambal "
    "smooth; fry in 2 tbsp oil over medium heat 6 minutes, stirring, "
    "until dark red, thick and oil separates.\n"
    "Grill skin-side down over medium coals or a grill pan 10 minutes "
    "until skin blisters and chars. Turn; grill 8 minutes. Spoon "
    "sambal over chicken in a pan, add water and sugar, cover and "
    "simmer on low 12 minutes, turning once, until juices run clear "
    "and a thigh reads 75C. Uncover; return to grill 3 minutes per "
    "side, basting with pan sauce, until glossy and clings. Rest "
    "5 minutes; quarter and serve."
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
