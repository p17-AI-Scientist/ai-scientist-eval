Two traditional stereo matching criteria are:

1. **Sum of Squared Differences (SSD):**
   \[
   C_{\text{SSD}}(x,y,d)=\sum_{(u,v)\in W}\left(I_L(u,v)-I_R(u-d,v)\right)^2,
   \]
   where \(W\) is a local matching window and \(d\) is the disparity. The best match minimizes this cost.

2. **Normalized Cross-Correlation (NCC):**
   \[
   C_{\text{NCC}}(x,y,d)=
   \frac{\sum_{(u,v)\in W}\left(I_L(u,v)-\bar I_L\right)\left(I_R(u-d,v)-\bar I_R\right)}
   {\sqrt{\sum_{(u,v)\in W}\left(I_L(u,v)-\bar I_L\right)^2}
    \sqrt{\sum_{(u,v)\in W}\left(I_R(u-d,v)-\bar I_R\right)^2}},
   \]
   where \(\bar I_L\) and \(\bar I_R\) are local means. The best match maximizes this normalized correlation, making it more robust to affine intensity changes than SSD.
