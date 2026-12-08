

## Definitions of Precision and Recall

In the context of object recognition or binary classification, the performance metrics are defined based on the following counts:
- $TP$ (**True Positive**): The number of instances that are actually positive and are correctly predicted as positive.
- $TN$ (**True Negative**): The number of instances that are actually negative and are correctly predicted as negative.
- $FP$ (**False Positive**): The number of instances that are actually negative but are incorrectly predicted as positive.
- $FN$ (**False Negative**): The number of instances that are actually positive but are incorrectly predicted as negative.

**Precision** measures the exactness of the positive predictions. It represents the proportion of predicted positive instances that are actually positive. It is computed as:
$$
\text{Precision} = \frac{TP}{TP + FP}
$$

**Recall** (also known as Sensitivity or True Positive Rate) measures the completeness of the positive predictions. It represents the proportion of actual positive instances that are correctly identified by the model. It is computed as:
$$
\text{Recall} = \frac{TP}{TP + FN}
$$