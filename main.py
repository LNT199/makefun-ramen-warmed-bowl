"""Print the ramen recipe and save it when the contest output is writable."""

from pathlib import Path

recipe = "Whisk 2tbsp miso,1tbsp soy,1tsp sesame oil,grated ginger+garlic in a warmed bowl; flood with 450ml hot chicken stock till glossy; add 120g ramen (90s),6½-min egg,scallions,chili crisp."
print(recipe)
try:
    Path("/output/entry.txt").write_text(recipe, encoding="utf-8")
except OSError:
    pass
