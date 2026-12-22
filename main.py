import os

TEXT = (
    "Fry 1 egg in 2 tsp hot oil, medium-high, 90 sec till edges lace, "
    "then splash 2 tsp soy sauce round the pan edge for 10 sec. "
    "It caramelizes on the crisp white; yolk stays silky.\n"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
