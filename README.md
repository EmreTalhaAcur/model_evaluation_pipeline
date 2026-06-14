# Custom Machine Learning Evaluation & Matrix Pipeline

This project implements a pure, framework-free **Machine Learning Evaluation Pipeline** from scratch in Python to compute essential classification metrics (Confusion Matrix, Precision, Recall, F1-Score, and Accuracy) and generate structural optimization feedback.

## 🧠 Core Evaluation Mechanics
Instead of relying on abstract wrappers like Scikit-Learn, this engine processes prediction arrays directly to expose model behavior:
* **Granular Matrix Extractor (`calculator.py`):** Explicitly isolates True Positives (TP), False Positives (FP), False Negatives (FN), and True Negatives (TN) via conditional matrix tracking.
* **Zero-Division Proof Metrics:** Calculates Precision, Recall, and F1-Score mathematically, introducing an epsilon buffer ($1e-7$) to guarantee runtime stability against zero-denominator boundaries.
* **Automated Engineering Feedback (`reporter.py`):** Leverages internal heuristic evaluation to analyze the operational trade-off between Precision (False Alarm suppression) and Recall (Missed Target reduction), streaming programmatic debugging suggestions directly to the console.

## 🛠️ Tech Stack
* Python 3

## 📦 Installation & Usage
```bash
python3 main.py