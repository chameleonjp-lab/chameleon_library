"""Self-authored arithmetic checks on the published values, not raw data."""
import json

species = [204, 183, 224, 164, 64, 8]
male = [126, 92, 114, 41, 8, 0]
female = [78, 99, 128, 133, 56, 8]
sex_sums = [m + f for m, f in zip(male, female)]
differences = [s - t for s, t in zip(sex_sums, species)]
possible_percentages = [round(k / 8 * 100, 1) for k in range(9)]
assert differences == [0, 8, 18, 10, 0, 0]
assert sum(species) == 847 and sum(sex_sums) == 883
assert 57.1 not in possible_percentages
print(json.dumps({"species_row_sum": sum(species), "sex_rows_sum": sum(sex_sums),
                  "monthly_difference": differences, "possible_percentages_at_n8": possible_percentages,
                  "actual_analysis_denominator": None,
                  "limit": "Displayed fecal-sample counts, not unique animals. No inferred correction."}, indent=2))

