import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import pickle
import warnings
warnings.filterwarnings('ignore')

# ── 1. LOAD DATA ──────────────────────────────────────────────────
print("=" * 50)
print("   BANGALORE HOUSE PRICE PREDICTION V2")
print("=" * 50)

df = pd.read_csv("dataset/housing.csv")
print(f"\n✅ Dataset Loaded: {df.shape[0]} rows, {df.shape[1]} cols")

# ── 2. CLEANING ───────────────────────────────────────────────────

# Extract BHK
df['bhk'] = df['size'].str.extract(r'(\d+)').astype(float)

# Clean sqft
def convert_sqft(x):
    try:
        if '-' in str(x):
            vals = str(x).split('-')
            return (float(vals[0]) + float(vals[1])) / 2
        return float(x)
    except:
        return np.nan

df['total_sqft'] = df['total_sqft'].apply(convert_sqft)

# Drop nulls
df.dropna(subset=['total_sqft', 'bath', 'price', 'bhk', 'location'], inplace=True)

# Strip location whitespace
df['location'] = df['location'].str.strip()

# Keep top 50 locations, rest → 'other'
top_locations = df['location'].value_counts().head(50).index.tolist()
df['location'] = df['location'].apply(
    lambda x: x if x in top_locations else 'other'
)

# Remove outliers
df['price_per_sqft'] = df['price'] * 100000 / df['total_sqft']
df = df[df['price_per_sqft'] < df['price_per_sqft'].quantile(0.99)]
df = df[df['price_per_sqft'] > df['price_per_sqft'].quantile(0.01)]
df = df[df['bath'] < df['bhk'] + 2]
df = df[df['total_sqft'] / df['bhk'] >= 300]

print(f"✅ After Cleaning: {df.shape[0]} rows")

# ── 3. ONE HOT ENCODING ───────────────────────────────────────────
df = pd.get_dummies(df, columns=['location'], drop_first=True)

# Save column list (needed in app.py to match feature order)
location_cols = [col for col in df.columns if col.startswith('location_')]

with open("columns.pkl", "wb") as f:
    pickle.dump({
        'top_locations': top_locations,
        'location_cols': location_cols,
        'data_columns': ['total_sqft', 'bath', 'bhk'] + location_cols
    }, f)

print(f"✅ One-Hot Encoding done — {len(location_cols)} location columns")

# ── 4. FEATURES & TARGET ──────────────────────────────────────────
feature_cols = ['total_sqft', 'bath', 'bhk'] + location_cols
X = df[feature_cols]
y = df['price']

# ── 5. TRAIN / TEST SPLIT ─────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"\n✅ Split — Train: {X_train.shape[0]}, Test: {X_test.shape[0]}")

# ── 6. LINEAR REGRESSION ──────────────────────────────────────────
print("\n── Training Linear Regression ──")
lr = LinearRegression()
lr.fit(X_train, y_train)
y_pred_lr = lr.predict(X_test)

rmse_lr = np.sqrt(mean_squared_error(y_test, y_pred_lr))
r2_lr   = r2_score(y_test, y_pred_lr)
print(f"   RMSE : {rmse_lr:,.2f} Lakhs")
print(f"   R²   : {r2_lr:.4f}")

# ── 7. RANDOM FOREST ──────────────────────────────────────────────
print("\n── Training Random Forest ──")
rf = RandomForestRegressor(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)

rmse_rf = np.sqrt(mean_squared_error(y_test, y_pred_rf))
r2_rf   = r2_score(y_test, y_pred_rf)
print(f"   RMSE : {rmse_rf:,.2f} Lakhs")
print(f"   R²   : {r2_rf:.4f}")

# ── 8. COMPARISON ─────────────────────────────────────────────────
print("\n── Model Comparison ──")
print(f"{'Model':<20} {'RMSE':>12} {'R² Score':>10}")
print("-" * 44)
print(f"{'Linear Regression':<20} {rmse_lr:>12,.2f} {r2_lr:>10.4f}")
print(f"{'Random Forest':<20} {rmse_rf:>12,.2f} {r2_rf:>10.4f}")

best_model = rf if r2_rf > r2_lr else lr
best_name  = "Random Forest" if r2_rf > r2_lr else "Linear Regression"
print(f"\n✅ Best Model: {best_name}")

# ── 9. SAVE MODEL ─────────────────────────────────────────────────
with open("model.pkl", "wb") as f:
    pickle.dump(best_model, f)
print("✅ Model saved as model.pkl")

# ── 10. VISUALIZATIONS ────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Bangalore House Price Prediction V2", fontsize=16, fontweight='bold')

axes[0].scatter(y_test, y_pred_rf, alpha=0.4, color='steelblue')
axes[0].plot([y_test.min(), y_test.max()],
             [y_test.min(), y_test.max()], 'r--', lw=2)
axes[0].set_xlabel("Actual Price (Lakhs)")
axes[0].set_ylabel("Predicted Price (Lakhs)")
axes[0].set_title("Actual vs Predicted")

axes[1].hist(df['price'], bins=50, color='steelblue', edgecolor='white')
axes[1].set_title("Price Distribution (₹ Lakhs)")
axes[1].set_xlabel("Price")
axes[1].set_ylabel("Frequency")

plt.tight_layout()
plt.savefig("analysis.png", dpi=150, bbox_inches='tight')
plt.show()
print("✅ Visualization saved")

print("\n" + "=" * 50)
print("   ✅ MODEL TRAINING COMPLETE")
print("=" * 50)