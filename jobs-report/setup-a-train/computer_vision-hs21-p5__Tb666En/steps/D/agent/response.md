

### Definitions of Precision and Recall

In binary classification for object recognition (e.g., determining whether a BoW feature vector corresponds to a specific object category or not), performance is evaluated using the four fundamental components of the confusion matrix:

*   **True Positives ($TP$):** The number of positive instances (e.g., images containing the target object) that are correctly classified as positive.
*   **True Negatives ($TN$):** The number of negative instances (e.g., images not containing the target object) that are correctly classified as negative.
*   **False Positives ($FP$):** The number of negative instances that are incorrectly classified as positive (Type I error).
*   **False Negatives ($FN$):** The number of positive instances that are incorrectly classified as negative (Type II error).

**Precision** measures the exactness of the positive predictions. It answers the question: *"Of all the instances predicted as positive, how many were actually positive?"* It is computed as:
$$ \text{Precision} = \frac{TP}{TP + FP} $$

**Recall** (also known as Sensitivity or True Positive Rate) measures the completeness of the positive identification. It answers the question: *"Of all the actual positive instances, how many did the classifier correctly identify?"* It is computed as:
$$ \text{Recall} = \frac{TP}{TP + FN} $$

These metrics are particularly relevant in BoW classification because the high-dimensional, quantized feature space is prone to ambiguity. A classifier may retrieve many similar visual words from background clutter ($FP$), necessitating a high Precision threshold, while failing to detect object parts due to occlusion or quantization error ($FN$), necessitating a high Recall threshold. Together, they provide a rigorous measure of both retrieval accuracy and detection completeness.