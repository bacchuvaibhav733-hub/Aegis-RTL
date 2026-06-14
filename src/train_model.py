import os

import joblib
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import train_test_split


def train_trojan_classifier(dataset_path: str, model_output_path: str, results_dir: str):
    """
    Trains a Random Forest classifier to detect Hardware Trojans
    based on structural RTL features.
    """
    if not os.path.exists(dataset_path):
        raise FileNotFoundError(f"Dataset not found at {dataset_path}. Run dataset_generator.py first.")

    print("[*] Loading dataset...")
    df = pd.read_csv(dataset_path)

    X = df.drop(columns=["label"])
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    print("[*] Training Random Forest Classifier...")
    clf = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
    clf.fit(X_train, y_train)

    # Validation
    y_pred = clf.predict(X_test)
    y_prob = clf.predict_proba(X_test)[:, 1]

    print("\n[+] Classification Report:")
    print(classification_report(y_test, y_pred))

    auc_score = roc_auc_score(y_test, y_prob)
    print(f"[+] ROC AUC Score: {auc_score:.4f}")

    # Ensure output directories exist
    os.makedirs(os.path.dirname(model_output_path), exist_ok=True)
    os.makedirs(results_dir, exist_ok=True)

    # Save Model
    joblib.dump(clf, model_output_path)
    print(f"[+] Model saved to {model_output_path}")

    # Visualizations
    _plot_feature_importance(clf, X.columns, results_dir)
    _plot_confusion_matrix(y_test, y_pred, results_dir)
    _plot_roc_curve(y_test, y_prob, results_dir)
    print(f"[+] Result visualizations saved to {results_dir}")


def _plot_feature_importance(model, feature_names, results_dir):
    importances = model.feature_importances_
    df_imp = pd.DataFrame({"Feature": feature_names, "Importance": importances}).sort_values(by="Importance", ascending=False)

    plt.figure(figsize=(10, 6))
    sns.barplot(x="Importance", y="Feature", data=df_imp, palette="viridis")
    plt.title("Hardware Trojan Feature Importance (Random Forest)")
    plt.tight_layout()
    plt.savefig(os.path.join(results_dir, "feature_importance.png"))
    plt.close()


def _plot_confusion_matrix(y_true, y_pred, results_dir):
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(6, 5))
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Clean", "Trojan"],
        yticklabels=["Clean", "Trojan"],
    )
    plt.ylabel("Actual Label")
    plt.xlabel("Predicted Label")
    plt.title("Confusion Matrix - Trojan Detection")
    plt.tight_layout()
    plt.savefig(os.path.join(results_dir, "confusion_matrix.png"))
    plt.close()


def _plot_roc_curve(y_true, y_prob, results_dir):
    fpr, tpr, _ = roc_curve(y_true, y_prob)
    auc_score = roc_auc_score(y_true, y_prob)
    plt.figure(figsize=(8, 6))
    plt.plot(fpr, tpr, color="darkorange", lw=2, label=f"ROC curve (area = {auc_score:.2f})")
    plt.plot([0, 1], [0, 1], color="navy", lw=2, linestyle="--")
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("Receiver Operating Characteristic")
    plt.legend(loc="lower right")
    plt.savefig(os.path.join(results_dir, "roc_curve.png"))
    plt.close()


if __name__ == "__main__":
    train_trojan_classifier(
        dataset_path="data/processed/trojan_dataset.csv",
        model_output_path="models/trojan_classifier.pkl",
        results_dir="results/",
    )
