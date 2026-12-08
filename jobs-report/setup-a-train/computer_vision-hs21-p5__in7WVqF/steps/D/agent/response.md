

```markdown
## Question D: Definitions of Precision and Recall

In the context of evaluating a binary classification task (e.g., distinguishing between the presence and absence of a specific object in BoW classification), Precision and Recall are computed based on the counts of True Positives ($TP$), True Negatives ($TN$), False Positives ($FP$), and False Negatives ($FN$).

### 1. Precision
Precision measures the validity of the positive predictions. It quantifies the proportion of detected objects that are actually correct. It answers the question: "Out of all the images identified as containing the object, how many truly contained it?"

The definition is:
$$
\text{Precision} = \frac{TP}{TP + FP}
$$

### 2. Recall
Recall (also known as Sensitivity) measures the completeness of the detection. It quantifies the proportion of actual objects that were successfully identified. It answers the question: "Out of all the images that actually contained the object, how many did the model correctly find?"

The definition is:
$$
\text{Recall} = \frac{TP}{TP + FN}
$$

**Definitions of Components:**
*   **$TP$ (True Positive):** The model correctly predicts the presence of the object.
*   **$TN$ (True Negative):** The model correctly predicts the absence of the object.
*   **$FP$ (False Positive):** The model incorrectly predicts the presence of the object when it is not there.
*   **$FN$ (False Negative):** The model incorrectly predicts the absence of the object when it is actually there.
```