"""Reproduce per-portion estimates from the saved quantities and references."""
import json
from pathlib import Path
folder = Path(__file__).resolve().parent
refs = json.loads((folder / 'nutrition-values.json').read_text())
calc = json.loads((folder / 'nutrition-calculation.json').read_text())
totals = {k: 0.0 for k in calc['unroundedPerPortion']}
for row in calc['rows']:
    if row['excluded']:
        continue
    values = refs[row['foodKey']]['per100g']
    for key in totals:
        value = values[key]
        if key == 'carbs':
            value = max(0, values['carbs'] - values['fiber'])
        totals[key] += row['batchGrams'] / calc['servings'] / 100 * value
rounded = {k: round(v, 2) for k, v in totals.items()}
assert rounded == calc['roundedPerPortion']
print(json.dumps(rounded, ensure_ascii=False, indent=2))
