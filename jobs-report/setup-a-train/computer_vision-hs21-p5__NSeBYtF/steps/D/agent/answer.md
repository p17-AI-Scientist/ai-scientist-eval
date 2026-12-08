## Question D: Precision and Recall for BoW Classification

For a chosen “positive” class, let

- \(TP\): true positives — positive samples correctly classified as positive,
- \(TN\): true negatives — negative samples correctly classified as negative,
- \(FP\): false positives — negative samples incorrectly classified as positive,
- \(FN\): false negatives — positive samples incorrectly classified as negative.

The confusion matrix is

\[
\begin{array}{c|cc}
 & \text{predicted positive} & \text{predicted negative}\\
\hline
\text{actual positive} & TP & FN\\
\text{actual negative} & FP & TN
\end{array}
\]

### Precision

Precision measures how many of the samples predicted as positive are actually positive:

\[
\text{Precision}
=
\frac{TP}{TP+FP}.
\]

It is the fraction of predicted positives that are correct. A high precision means the classifier produces few false positives.

### Recall

Recall, also called sensitivity or true positive rate, measures how many of the actual positive samples are correctly detected:

\[
\text{Recall}
=
\frac{TP}{TP+FN}.
\]

It is the fraction of actual positives that are correctly classified as positive. A high recall means the classifier misses few positive samples.

### Notes

- \(TN\) does not appear in either Precision or Recall; it is used in measures such as accuracy and specificity.
- Accuracy would be
  \[
  \frac{TP+TN}{TP+TN+FP+FN}.
  \]
- In multi-class BoW classification, Precision and Recall are usually computed per class by treating that class as positive and all other classes as negative, and then averaged (e.g. macro-average or micro-average).

Thus, for BoW classification results,
\[
\boxed{\text{Precision}=\frac{TP}{TP+FP}},
\qquad
\boxed{\text{Recall}=\frac{TP}{TP+FN}}.
\]
