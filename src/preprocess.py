# src/preprocess.py
from __future__ import annotations
from pathlib import Path
import pandas as pd
from scipy.io import arff
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

def prepare_data(path: str | None = None):
    # Resolve default path relative to repo root: src/.. -> project root
    if path is None:
        repo_root = Path(__file__).resolve().parents[1]
        path = repo_root / "data" / "dataset_31_credit-g.arff"

    path = Path(path)  # normalize
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found at: {path}")

    # Load
    data, meta = arff.loadarff(str(path))
    df = pd.DataFrame(data)

    # Decode bytes -> str
    for c in df.select_dtypes(include=["object"]).columns:
        df[c] = df[c].apply(lambda x: x.decode("utf-8") if isinstance(x, (bytes, bytearray)) else x)

    df["class"] = df["class"].str.lower().str.strip()

    # Split
    X = df.drop(columns=["class"])
    y = df["class"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Preprocessor
    num_cols = X_train.select_dtypes(include=["int64", "float64"]).columns
    cat_cols = X_train.select_dtypes(exclude=["int64", "float64"]).columns

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler()),
            ]), num_cols),
            ("cat", Pipeline([
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("ohe", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
            ]), cat_cols),
        ],
        remainder="drop",
    )

    return X_train, X_test, y_train, y_test, preprocessor
