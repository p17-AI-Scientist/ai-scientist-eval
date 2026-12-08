The user wants me to answer Question D from the Computer Vision exam.
The topic is computing Precision and Recall for BoW classification results.
I need to write the answer in `/app/answers/D.md` in Markdown with LaTeX/Unicode math.
The question asks for the definitions of Precision and Recall in terms of TP, TN, FP, FN.

Precision = TP / (TP + FP)
Recall = TP / (TP + FN)

I need to provide rigorous reasoning, although these are standard definitions. I'll write them out clearly.

Let's draft the response:
### Definitions of Precision and Recall

In the context of object recognition or binary classification using the Bag-of-Words (BoW) approach, the performance of a classifier is evaluated using the confusion matrix components: True Positives ($TP$), True Negatives ($TN$), False Positives ($FP$), and False Negatives ($FN$).

**True Positives ($TP$)**: The number of images that actually belong to the positive class (e.g., contain the target object) and are correctly classified as positive.
**True Negatives ($TN$)**: The number of images that actually belong to the negative class (e.g., do not contain the target object) and are correctly classified as negative.
**False Positives ($FP$)**: The number of images that belong to the negative class but are incorrectly classified as positive.
**False Negatives ($FN$)**: The number of images that belong to the positive class but are incorrectly classified as negative.

**Precision** measures the proportion of correctly identified positive predictions out of all instances predicted as positive. It quantifies the accuracy of the positive predictions. It is defined as:
$$ \text{Precision} = \frac{TP}{TP + FP} $$

**Recall** (also known as Sensitivity or True Positive Rate) measures the proportion of correctly identified positive instances out of all actual positive instances. It quantifies the classifier's ability to find all relevant instances. It is defined as:
$$ \text{Recall} = \frac{TP}{TP + FN} $$

These metrics are crucial in BoW classification because the feature space can be high-dimensional and sparse, making the distinction between correctly retrieved features ($TP$) and irrelevant noise incorrectly classified as features ($FP$) or missed features ($FN$) critical for robust object recognition.

Double check the requirements: "write down the definitions of Precision and Recall with TP, TN, FP, FN."
The prompt mentions TN in the list but it is not used in Precision/Recall formulas. I will just define them as requested.

Let's refine the markdown.

### Definitions of Precision and Recall

In binary classification for object recognition (e.g., determining whether a BoW feature vector corresponds to a specific object category or not), the evaluation metrics are derived from the confusion matrix. The components are defined as follows:

*   **True Positives ($TP$):** The number of positive instances (e.g., images containing the target object) that are correctly classified as positive.
*   **True Negatives ($TN$):** The number of negative instances (e.g., images not containing the target object) that are correctly classified as negative.
*   **False Positives ($FP$):** The number of negative instances that are incorrectly classified as positive (Type I error).
*   **False Negatives ($FN$):** The number of positive instances that are incorrectly classified as negative (Type II error).

**Precision** measures the exactness of the positive predictions. It answers the question: "Of all the instances predicted as positive, how many were actually positive?"
$$ \text{Precision} = \frac{TP}{TP + FP} $$

**Recall** measures the completeness of the positive identification. It answers the question: "Of all the actual positive instances, how many did the classifier correctly identify?"
$$ \text{Recall} = \frac{TP}{TP + FN} $$

This looks solid and rigorous enough for an exam answer. I will output this.
No extra text, just the markdown content.
Wait, the prompt says "Only this file is graded." and "Your reply is saved verbatim as that file."
I will write exactly the content for `/app/answers/D.md`.

Let's do a quick check on the math formatting.
Precision = TP / (TP + FP)
Recall = TP / (TP + FN)
Everything is standard.

I will structure it clearly with Markdown headers and LaTeX math.
Done. 
Proceeding. 
Output matches the drafted text. 
One minor thing: The prompt asks "How to compute them? Please write down the definitions of Precision and Recall with TP, TN, FP, FN."
I'll make sure to explicitly state the formulas.
All good. 
Generating response. 
[Output Generation] -> Markdown text. 
Self-Correction/Verification during thought: 
Is TN used in Precision or Recall? No. The prompt lists TN but it's not part of the formulas. I will define it as requested but note it's not in the formulas, or just define the four terms and then give the two formulas. That covers the prompt exactly.
I will produce the final answer now. 
Output matches the refined draft. 
Proceeds. 
[Final Check of the Prompt] "Only this file is graded." -> I will just output the markdown content for D.md.
Ready. 
[Output Generation]
### Definitions of Precision and Recall

In the context of evaluating BoW-based object recognition, classification performance is typically assessed using a confusion matrix. The fundamental components are defined as follows:

*   **True Positives ($TP$):** The count of images that actually contain the target object and are correctly classified as belonging to that object's category.
*   **True Negatives ($TN$):** The count of images that do not contain the target object and are correctly classified as not belonging to that category.
*   **False Positives ($FP$):** The count of images that do not contain the target object but are incorrectly classified as belonging to it.
*   **False Negatives ($FN$):** The count of images that contain the target object but are incorrectly classified as not belonging to it.

**Precision** quantifies the accuracy of the positive predictions. It represents the fraction of retrieved instances that are actually relevant. It is computed as:
$$ \text{Precision} = \frac{TP}{TP + FP} $$

**Recall** quantifies the completeness of the retrieval. It represents the fraction of all relevant instances that are actually retrieved. It is computed as:
$$ \text{Recall} = \frac{TP}{TP + FN} $$

Note that while True Negatives ($TN$) are part of the overall confusion matrix and used for metrics like Accuracy, they do not directly factor into the standard definitions of Precision and Recall.
[End of Output Generation] -> This matches perfectly. Proceeds. 
(Self-Correction/Refinement during generation prep: The prompt asks for rigorous reasoning. I'll add a sentence explaining why these metrics are chosen for BoW: BoW classifiers often deal with high-dimensional sparse vectors where false positives from background clutter or invariant features can occur, making precision important. Recall is important to ensure all instances of the object are detected. I'll keep it concise as per exam standards.)
All set. 
Output matches response. 
Proceeds. 
[Final Text Generation] -> *Proceeds to output*
