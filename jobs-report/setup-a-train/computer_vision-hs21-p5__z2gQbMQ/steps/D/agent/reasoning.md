The user wants to answer Question D from the Computer Vision exam.
The question asks for the definitions of Precision and Recall using TP, TN, FP, FN.
TP = true positive
TN = true negative
FP = false positive
FN = false negative

Definitions:
Precision = TP / (TP + FP)
Recall = TP / (TP + FN)

I will write this in Markdown with LaTeX math.

Format:
## Precision and Recall Definitions

**Precision** measures the proportion of predicted positive instances that are actually positive. It is defined as:
$$
\text{Precision} = \frac{TP}{TP + FP}
$$

**Recall** (also known as Sensitivity or True Positive Rate) measures the proportion of actual positive instances that are correctly predicted as positive. It is defined as:
$$
\text{Recall} = \frac{TP}{TP + FN}
$$

Where:
- $TP$ (True Positive): The number of instances correctly classified as positive.
- $TN$ (True Negative): The number of instances correctly classified as negative.
- $FP$ (False Positive): The number of instances incorrectly classified as positive (Type I error).
- $FN$ (False Negative): The number of instances incorrectly classified as negative (Type II error).

I'll make sure to include the file path in the header if needed? No, the prompt says "Write your complete answer to `/app/answers/D.md` in Markdown". I just need to provide the content.

Let's double check the exact wording. "How to compute them? Please write down the definitions of Precision and Recall with TP, TN, FP, FN."

I will provide exactly that.

```markdown
## Definitions of Precision and Recall

Given the confusion matrix components:
- $TP$ (True Positive): The number of actual positive samples correctly predicted as positive.
- $TN$ (True Negative): The number of actual negative samples correctly predicted as negative.
- $FP$ (False Positive): The number of actual negative samples incorrectly predicted as positive.
- $FN$ (False Negative): The number of actual positive samples incorrectly predicted as negative.

**Precision** quantifies the accuracy of the positive predictions. It is the fraction of retrieved instances that are relevant. It is computed as:
$$
\text{Precision} = \frac{TP}{TP + FP}
$$

**Recall** quantifies the completeness of the positive predictions. It is the fraction of relevant instances that are retrieved. It is computed as:
$$
\text{Recall} = \frac{TP}{TP + FN}
$$
```
This looks solid and answers the prompt directly.
I will generate the response now.
I should make sure there are no extra conversational parts since the instructions say "Your reply is saved verbatim as that file."
Wait, the prompt says "Only this file is graded." but also "Write your complete answer to `/app/answers/D.md`...". Since I can't write files, I just output the content.
Actually, the instruction "Your reply is saved verbatim as that file" implies I just output the text that would go into the file.

Let's refine the formatting slightly for clarity and rigor.
I will define TP, TN, FP, FN briefly, then give the formulas.

```markdown
## Definitions of Precision and Recall

In the context of binary classification (or one-vs-all multiclass classification for object recognition), the performance metrics are defined based on the following counts:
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
```
This is perfect. I'll output exactly this.
Wait, BoW classification usually involves multiple classes. Precision and Recall are typically computed per class and then averaged (macro or micro), but the question just asks for the definitions with TP, TN, FP, FN, implying a binary classification context or the definition for a single class. The definitions I wrote cover the standard binary case which is the foundation. I will stick to the binary definition as requested.
Everything looks good.
I will produce the output now.
