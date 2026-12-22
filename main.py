import os

TEXT = (
    "Fry 1 egg in 2 tsp hot oil, medium-high, 90 sec till edges lace, "
    "yolk runny; splash 2 tsp soy sauce round pan edge 10 sec to "
    "caramelize; serve on 150g rice, break yolk as sauce: crisp, salty, silky.\n"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
