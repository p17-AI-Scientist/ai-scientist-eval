The user wants me to answer Question D from the Computer Vision exam.
Question D asks for two traditional matching criteria for stereo matching.
I need to write the answer in `/app/answers/D.md` in Markdown.
The answer should be rigorous but concise as it's a 1-point question.

Traditional matching criteria (cost functions) used in stereo matching include:
1.  Sum of Absolute Differences (SAD)
2.  Sum of Squared Differences (SSD)
3.  Normalized Cross-Correlation (NCC)

I will name two of these and briefly define them to be rigorous.

SAD: $\sum (I_1(x,y) - I_2(x+d, y))^2$ or absolute.
SSD: $\sum (I_1(x,y) - I_2(x+d, y))^2$
NCC: Correlation coefficient.

I will provide SAD and NCC as they are distinct and common. Or SAD and SSD. Let's go with SAD and NCC as they represent intensity difference and correlation approaches.

Drafting the answer:
Two traditional matching criteria for stereo matching are:

1.  **Sum of Absolute Differences (SAD)**: This metric computes the sum of absolute intensity differences between the reference window in the left image and a candidate window in the right image shifted by disparity $d$. It is robust to outliers and non-linear illumination changes compared to SSD.
    $$ C_{SAD}(d) = \sum_{x,y} |I_L(x,y) - I_R(x+d,y)| $$

2.  **Normalized Cross-Correlation (NCC)**: This metric measures the linear correlation between the reference and candidate windows, normalized by their standard deviations. It is invariant to linear changes in brightness and contrast.
    $$ C_{NCC}(d) = \frac{\sum (I_L - \mu_L)(I_R - \mu_R)}{\sqrt{\sum (I_L - \mu_L)^2 \sum (I_R - \mu_R)^2}} $$

This looks good.
