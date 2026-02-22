import matplotlib.pyplot as plt
import numpy as np

# ================================
# Data from your actual results
# ================================

datasets = ["Clean", "Adversarial", "Realistic"]

# --- Recall Values ---
signature_recall = [1.00, 0.62, 0.52]
heuristic_recall = [0.05, 0.03, 0.03]

logistic_recall = [1.00, 1.00, 0.99]
svm_recall = [1.00, 1.00, 1.00]
rf_recall = [1.00, 1.00, 1.00]

# --- Accuracy Values ---
signature_accuracy = [1.00, 0.77, 0.89]
heuristic_accuracy = [0.53, 0.41, 0.77]

logistic_accuracy = [0.99, 0.99, 1.00]
svm_accuracy = [0.99, 1.00, 1.00]
rf_accuracy = [1.00, 1.00, 1.00]

# ==========================================
# Figure 4.1 – Rule-Based Recall Degradation
# ==========================================
plt.figure()
plt.plot(datasets, signature_recall, marker='o')
plt.plot(datasets, heuristic_recall, marker='o')
plt.title("Figure 4.1 – Rule-Based Recall Across Dataset Complexity")
plt.ylabel("Recall")
plt.xlabel("Dataset")
plt.ylim(0, 1.1)
plt.legend(["Signature-Based", "Heuristic-Based"])
plt.savefig("figure_4_1_rule_based_recall.png")
plt.close()

# ==========================================
# Figure 4.2 – Machine Learning Recall Stability
# ==========================================
plt.figure()
plt.plot(datasets, logistic_recall, marker='o')
plt.plot(datasets, svm_recall, marker='o')
plt.plot(datasets, rf_recall, marker='o')
plt.title("Figure 4.2 – ML Recall Across Dataset Complexity")
plt.ylabel("Recall")
plt.xlabel("Dataset")
plt.ylim(0, 1.1)
plt.legend(["Logistic Regression", "SVM", "Random Forest"])
plt.savefig("figure_4_2_ml_recall.png")
plt.close()

# ==========================================
# Figure 4.3 – Realistic Dataset Comparison
# ==========================================
methods = ["Signature", "Heuristic", "Logistic", "SVM", "RF"]
realistic_recall = [0.52, 0.03, 0.99, 1.00, 1.00]

plt.figure()
plt.bar(methods, realistic_recall)
plt.title("Figure 4.3 – Detection Recall (Realistic Dataset)")
plt.ylabel("Recall")
plt.ylim(0, 1.1)
plt.savefig("figure_4_3_realistic_comparison.png")
plt.close()

# ==========================================
# Figure 4.4 – Accuracy Comparison (All Methods)
# ==========================================
x = np.arange(len(datasets))
width = 0.15

plt.figure()
plt.bar(x - 2*width, signature_accuracy, width)
plt.bar(x - width, heuristic_accuracy, width)
plt.bar(x, logistic_accuracy, width)
plt.bar(x + width, svm_accuracy, width)
plt.bar(x + 2*width, rf_accuracy, width)

plt.xticks(x, datasets)
plt.title("Figure 4.4 – Accuracy Comparison Across Datasets")
plt.ylabel("Accuracy")
plt.ylim(0, 1.1)
plt.legend(["Signature", "Heuristic", "Logistic", "SVM", "RF"])
plt.savefig("figure_4_4_accuracy_comparison.png")
plt.close()

print("All Chapter 4 graphs generated successfully.")
