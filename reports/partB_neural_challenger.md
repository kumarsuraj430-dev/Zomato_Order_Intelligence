
# Part B — Stage 3: Neural Network Challenger

## 1. Architecture

- Input features: 16
- Hidden layer 1: 64 neurons
- Hidden layer 2: 32 neurons
- Activation: ReLU
- Batch normalization: Both hidden layers
- Output: One cancellation-risk logit
- Parameter count: 3,393
- Manual and PyTorch parameter counts matched.

## 2. Training configuration

- Loss: Weighted BCEWithLogitsLoss
- Positive class weight: 14.2843
- Optimizer: Adam
- Learning rate: 0.001
- Batch size: 256
- Validation split: Stratified 20%
- Maximum epochs: 60
- Early stopping patience: 8
- Scheduler: ReduceLROnPlateau


## 3A. Epoch-by-epoch training history

| Epoch | Training Loss | Validation PR-AUC | Learning Rate |
|---:|---:|---:|---:|
| 1 | 1.3033 | 0.1883 | 0.001000 |
| 2 | 1.1243 | 0.2302 | 0.001000 |
| 3 | 1.0751 | 0.2543 | 0.001000 |
| 4 | 1.0459 | 0.2710 | 0.001000 |
| 5 | 1.0273 | 0.2663 | 0.001000 |
| 6 | 1.0184 | 0.2701 | 0.001000 |
| 7 | 1.0038 | 0.2784 | 0.001000 |
| 8 | 0.9942 | 0.2746 | 0.001000 |
| 9 | 0.9825 | 0.2689 | 0.001000 |
| 10 | 0.9817 | 0.2624 | 0.001000 |
| 11 | 0.9769 | 0.2732 | 0.000500 |
| 12 | 0.9594 | 0.2708 | 0.000500 |
| 13 | 0.9568 | 0.2723 | 0.000500 |
| 14 | 0.9536 | 0.2702 | 0.000500 |
| 15 | 0.9511 | 0.2747 | 0.000250 |

## 3. Training results

- Epochs completed: 15
- Best epoch: 7
- Best validation PR-AUC: 0.2784
- Model saved: models/cancel_mlp.pt
- Reload verification maximum logit difference: 0.00000000

## 4. Final test comparison

Common threshold: 0.09

| Metric | Logistic Regression | Neural Network |
|---|---:|---:|
| PR-AUC | 0.3134 | 0.3171 |
| Accuracy | 0.8110 | 0.1120 |
| Precision | 0.1996 | 0.0681 |
| Recall | 0.6242 | 0.9873 |
| Cost per 1,000 orders | Rs. 5424.33 | Rs. 13407.19 |

## 5. Recommendation

Logistic Regression is recommended for deployment.
Although the Neural Network achieved marginally higher test PR-AUC
and higher recall, it generated substantially more false positives.
Its business cost was Rs. 13,407.19 per 1,000 orders, compared
with Rs. 5,424.33 for Logistic Regression. Logistic Regression
also offers better interpretability and a more manageable
operational workload. The Neural Network should be retained
as a challenger for future improvement.

## 6. Saved artifacts

- models/cancel_mlp.pt
- reports/partB_neural_training_history.csv
- reports/partB_neural_model_comparison.csv
- reports/partB_neural_challenger.md
