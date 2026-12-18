from pathlib import Path

# Matcha contingency, shaken cluster instead of layered:
# cold-shake everything, froth from ice, grams exact,
# and the owl barista approves of anything shaken awake.
RECIPE = (
    "5g ceremonial matcha, 50g water at 70C, 160g oat milk, "
    "10g agave (5g if sweet-grade, 15g if culinary), 140g ice. "
    "Sift matcha into shaker, add water, whisk 20s to foam. "
    "Add milk, agave, half the ice; shake hard 15s until the "
    "tin frosts. Strain over remaining ice. Tip: shake, do "
    "not stir, for cafe froth; water over 80C turns it bitter."
)


def main() -> None:
    if not 1 <= len(RECIPE) <= 500:
        raise ValueError("recipe must be 1 to 500 characters")
    if "70C" not in RECIPE or "shake" not in RECIPE:
        raise ValueError("temperature and shake are the method")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
