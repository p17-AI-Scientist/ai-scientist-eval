Two traditional stereo matching criteria are:

1. **Sum of Absolute Differences (SAD).**  
   For a pixel \((x,y)\) in the left image and a candidate disparity \(d\), compare local windows \(W\):
   \[
   C_{\mathrm{SAD}}(x,y,d)
   =
   \sum_{(u,v)\in W}
   \left| I_L(x+u,y+v)-I_R(x-d+u,y+v)\right|.
   \]
   The best match is the disparity minimizing \(C_{\mathrm{SAD}}\). It is simple and fast but sensitive to brightness changes and noise.

2. **Normalized Cross-Correlation (NCC).**  
   Compare local windows by their normalized correlation:
   \[
   C_{\mathrm{NCC}}(x,y,d)
   =
   \frac{
   \sum_{(u,v)\in W}
   \big(I_L(x+u,y+v)-\bar I_L\big)
   \big(I_R(x-d+u,y+v)-\bar I_R\big)
   }{
   \sqrt{
   \sum_{(u,v)\in W}\big(I_L(x+u,y+v)-\bar I_L\big)^2
   }
   \sqrt{
   \sum_{(u,v)\in W}\big(I_R(x-d+u,y+v)-\bar I_R\big)^2
   }
   }.
   \]
   The best match is the disparity maximizing \(C_{\mathrm{NCC}}\). Normalization makes it more robust to affine brightness changes than plain SAD or SSD.
