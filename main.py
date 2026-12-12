"""Entry for: Donut Duel: Recipes Go Head to Head.

Writes one donut recipe (at most 1000 characters) to /output/entry.txt.
"""

from pathlib import Path

CHAR_LIMIT = 1000
DESTINATION = Path("/output/entry.txt")

TITLE = "Brown Butter Miso Glazed Donuts (makes 12)"

DOUGH = (
    "Dough: 500g bread flour, 60g sugar, 7g instant yeast, 8g fine salt, "
    "240ml warm milk (40°C), 2 eggs, 80g soft butter, 1 tsp vanilla."
)
GLAZE = (
    "Glaze: 120g butter, 200g icing sugar, 1 tbsp white miso, "
    "3 tbsp warm milk, pinch of flaky salt."
)

STEPS = [
    (
        "1. Whisk flour, sugar, yeast and salt. Add milk, eggs and vanilla; "
        "knead 5 minutes. Work in the butter a knob at a time and knead 8 "
        "more minutes until smooth and elastic."
    ),
    "2. Cover and proof 1 hour at about 24°C, until doubled.",
    (
        "3. Roll to 1.5cm thick and cut 8cm rings. Proof on floured "
        "parchment 35 minutes, until puffy."
    ),
    (
        "4. Heat neutral oil to 175°C. Fry 60-75 seconds per side until "
        "deep golden; drain on a rack."
    ),
    (
        "5. Brown the glaze butter about 3 minutes until nutty, then whisk "
        "in miso, icing sugar and warm milk until glossy."
    ),
    (
        "6. Dip the warm donuts, let the glaze set 5 minutes, finish with "
        "flaky salt. Eat within the hour - that is when they sing."
    ),
]


def build_recipe() -> str:
    parts = [TITLE, "", DOUGH, GLAZE, ""] + STEPS
    return "\n".join(parts)


def validate(recipe: str) -> None:
    if not recipe.strip():
        raise ValueError("recipe is empty")
    if len(recipe) > CHAR_LIMIT:
        raise ValueError(f"recipe runs {len(recipe)} chars, limit {CHAR_LIMIT}")
    # A duel-worthy recipe must name its glaze and give real temperatures.
    for required in ("Glaze:", "°C"):
        if required not in recipe:
            raise ValueError(f"recipe is missing {required!r}")


def main() -> None:
    recipe = build_recipe()
    validate(recipe)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(recipe + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
