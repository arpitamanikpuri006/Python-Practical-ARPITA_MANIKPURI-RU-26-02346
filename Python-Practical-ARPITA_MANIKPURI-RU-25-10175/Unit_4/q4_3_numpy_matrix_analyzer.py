# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 4 | Question: 4.3
# NumPy Numerical Weather/Sales Matrix Analyzer
import numpy as np

np.random.seed(42)
flat = np.random.randint(50, 500, size=120).astype(float)   # 1D array of 120 values
flat[[5, 47, 90]] = np.nan                                  # simulate invalid readings

matrix = flat.reshape(30, 4)        # 30 days x 4 stores/cities
weekly = flat.reshape(3, 10, 4)     # 3 weeks x 10 days x 4 stores
stores = ["Durg", "Raipur", "Bhilai", "Bilaspur"]

print("Matrix shape:", matrix.shape, "| Weekly shape:", weekly.shape)

# Row-wise and column-wise statistics
print("\nRow-wise sum (first 5 days):", np.nansum(matrix, axis=1)[:5])
print("Column-wise mean:", np.round(np.nanmean(matrix, axis=0), 2))
print("Column-wise std :", np.round(np.nanstd(matrix, axis=0), 2))
print("Day with max total:", np.nanargmax(np.nansum(matrix, axis=1)))
print("Store with max average:", stores[int(np.nanargmax(np.nanmean(matrix, axis=0)))])

# Slicing
print("\nWeek 2, all days/stores (shape):", weekly[1].shape)
print("Store 3 across all days (first 5):", matrix[:5, 2])

# Boolean indexing for outliers above 90th percentile
p90 = np.nanpercentile(matrix, 90)
outlier_mask = matrix > p90
print(f"\n90th percentile = {p90:.2f}, outliers found = {np.sum(outlier_mask)}")
print("Outlier values:", matrix[outlier_mask])

# Broadcasting: percentage share per day and per-store tax conversion
share = matrix / np.nansum(matrix, axis=1, keepdims=True) * 100
tax_rates = np.array([1.05, 1.10, 1.08, 1.12])          # shape (4,) broadcast over (30,4)
taxed = matrix * tax_rates
print("\nShare of day 1 (%):", np.round(share[0], 2))
print("Taxed first row:", np.round(taxed[0], 2))

# Replace invalid values with median (masked)
masked = np.ma.masked_invalid(matrix)
medians = np.ma.median(masked, axis=0).filled(np.nan)
cleaned = np.where(np.isnan(matrix), medians, matrix)
print("\nInvalid entries before:", int(np.isnan(matrix).sum()),
      "| after:", int(np.isnan(cleaned).sum()))
print("Cleaned matrix (first 3 rows):\n", np.round(cleaned[:3], 2))
