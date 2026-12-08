# Precision and Recall

For a binary classification problem, fix one class as the **positive** class and the other as the **negative** class. For a set of predictions, define:

- \(TP\): true positives — positive instances correctly classified as positive.
- \(TN\): true negatives — negative instances correctly classified as negative.
- \(FP\): false positives — negative instances incorrectly classified as positive.
- \(FN\): false negatives — positive instances incorrectly classified as negative.

The confusion matrix is therefore:

| | Predicted positive | Predicted negative |
|---|---:|---:|
| Actual positive | \(TP\) | \(FN\) |
| Actual negative | \(FP\) | \(TN\) |

## Precision

Precision measures how many of the instances predicted as positive are actually positive:

\[
\text{Precision}
=
\frac{TP}{TP+FP}.
\]

The denominator \(TP+FP\) is the total number of positive predictions. A high precision means that the classifier produces few false positives.

## Recall

Recall, also called sensitivity or true positive rate, measures how many of the actual positive instances are correctly found:

\[
\text{Recall}
=
\frac{TP}{TP+FN}.
\]

The denominator \(TP+FN\) is the total number of actual positive instances. A high recall means that the classifier produces few false negatives.

## Role of \(TN\)

The true negative count \(TN\) does not appear in either Precision or Recall. It is used in other measures such as accuracy:

\[
\text{Accuracy}
=
\frac{TP+TN}{TP+TN+FP+FN}.
\]

Precision and Recall therefore focus on the positive class and on different types of errors:
\[
\text{Precision} \text{ penalizes } FP,
\qquad
\text{Recall} \text{ penalizes } FN.
\]
