

# Question D: Traditional Matching Criteria

Two traditional matching criteria used in stereo matching to compute the similarity between a window of pixels in the left image and a candidate window in the right image are:

1.  **Sum of Absolute Differences (SAD)**
    This is one of the most common and computationally efficient matching metrics. It calculates the sum of the absolute intensity differences between corresponding pixels in two windows. For windows $W_L$ and $W_R$ of size $k \times k$:
    $$ \text{SAD}(W_L, W_R) = \sum_{(x,y) \in W} |I_L(x,y) - I_R(x,y)| $$
    It is robust to outliers compared to SSD but is not invariant to linear changes in illumination.

2.  **Sum of Squared Differences (SSD)**
    This metric calculates the sum of the squared differences between corresponding pixels. It is closely related to the Euclidean distance between the pixel vectors in the two windows.
    $$ \text{SSD}(W_L, W_R) = \sum_{(x,y) \in W} (I_L(x,y) - I_R(x,y))^2 $$
    SSD penalizes large errors more heavily than SAD, making it sensitive to noise and outliers.

*(Note: **Normalized Cross-Correlation (NCC)** is another valid traditional criterion often used because it is robust to affine changes in illumination.)*