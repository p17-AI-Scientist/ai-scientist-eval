

Two traditional matching criteria for stereo matching are:

1.  **Sum of Absolute Differences (SAD)**: This metric calculates the sum of the absolute differences in intensity between corresponding pixels in the left and right image windows. It is computationally efficient and robust to non-linear illumination changes.
    $$ \text{SAD}(d) = \sum_{(x,y) \in W} |I_L(x,y) - I_R(x+d, y)| $$

2.  **Normalized Cross-Correlation (NCC)**: This metric computes the correlation coefficient between the pixel intensities of the reference window and the candidate window. It is invariant to linear changes in brightness and contrast (gain and offset).
    $$ \text{NCC}(d) = \frac{\sum_{(x,y) \in W} (I_L(x,y) - \mu_L)(I_R(x+d, y) - \mu_R)}{\sigma_L \sigma_R} $$
    where $\mu$ and $\sigma$ denote the mean and standard deviation of the respective windows.