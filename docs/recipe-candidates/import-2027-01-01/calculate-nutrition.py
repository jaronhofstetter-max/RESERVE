"""Reproduce saved ingredient estimates; no network or hidden nutrient assumptions."""
import json
from pathlib import Path
folder = Path(__file__).resolve().parent
refs = json.loads((folder / 'nutrition-values.json').read_text())
calc = json.loads((folder / 'nutrition-calculation.json').read_text())
totals = {k: 0.0 for k in calc['unroundedPerPortion']}
for row in calc['rows']:
    if row['excluded']:
        continue
    ref = refs[row['foodKey']]
    for key in totals:
        value = ref['per100g'][key]
        if key == 'carbs' and ref.get('carbohydrateBasis') == 'total-including-fiber':
            value = max(0, value - ref['per100g']['fiber'])
        totals[key] += row['batchGrams'] / calc['servings'] / 100 * value
rounded = {k: round(v, 2) for k, v in totals.items()}
assert rounded == calc['roundedPerPortion']
print(json.dumps(rounded, ensure_ascii=False, indent=2))
