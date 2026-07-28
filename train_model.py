import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report
import pickle
import os

# 1. Baca dataset
df = pd.read_csv("dataset.csv")
print(f"Total data: {len(df)} baris")
print(df["label"].value_counts())

# 2. Pisahkan fitur (X) dan label (y)
X = df.drop("label", axis=1)
y = df["label"]

# 3. Bagi data: 80% untuk training, 20% untuk testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Latih model KNN
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)

# 5. Evaluasi model dengan data yang belum pernah dilihat model (X_test)
y_pred = model.predict(X_test)
akurasi = accuracy_score(y_test, y_pred)
print(f"\nAkurasi model pada data uji: {akurasi * 100:.2f}%")
print("\nDetail performa per pose:")
print(classification_report(y_test, y_pred))

# 6. Simpan model ke file
# Buat folder models jika belum ada
os.makedirs("models", exist_ok=True)

with open("models/pose_classifier.pkl", "wb") as f:
    pickle.dump(model, f)

print("\nModel berhasil disimpan di models/pose_classifier.pkl")