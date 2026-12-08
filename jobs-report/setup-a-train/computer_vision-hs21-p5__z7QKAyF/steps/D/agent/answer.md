## Question D — Precision and Recall

For a binary classification problem, let the confusion matrix entries be:

- \(TP\): true positives — positive examples correctly classified as positive.
- \(TN\): true negatives — negative examples correctly classified as negative.
- \(FP\): false positives — negative examples incorrectly classified as positive.
- \(FN\): false negatives — positive examples incorrectly classified as negative.

The total number of examples is

\[
TP+TN+FP+FN.
\]

### Precision

Precision is the fraction of predicted positives that are actually positive:

\[
\boxed{
\mathrm{Precision} = \frac{TP}{TP+FP}
}
\]

It measures how reliable a positive prediction is. A high precision means that when the classifier predicts “positive,” it is usually correct.

### Recall

Recall, also called sensitivity or true positive rate, is the fraction of actual positives that are correctly detected:

\[
\boxed{
\mathrm{Recall} = \frac{TP}{TP+FN}
}
\]

It measures how many of the true positive examples the classifier succeeds in finding. A high recall means few positive examples are missed.

### Remarks

- Precision uses \(FP\) in the denominator: false positives reduce precision.
- Recall uses \(FN\) in the denominator: false negatives reduce recall.
- \(TN\) does not appear in either Precision or Recall, although it is used in metrics such as accuracy:
  \[
  \mathrm{Accuracy}=\frac{TP+TN}{TP+TN+FP+FN}.
  \]
- Precision and Recall are often combined in the \(F_1\)-score:
  \[
  F_1 = 2\cdot\frac{\mathrm{Precision}\cdot\mathrm{Recall}}{\mathrm{Precision}+\mathrm{Recall}}.
  \]

If a denominator is zero, the corresponding metric is usually defined as zero by convention.
