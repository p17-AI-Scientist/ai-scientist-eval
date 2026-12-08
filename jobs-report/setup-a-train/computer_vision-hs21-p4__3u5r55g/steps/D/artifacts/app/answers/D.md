Two traditional stereo matching criteria are:

1. **Sum of Absolute Differences (SAD)**  
   For a pixel \((x,y)\) in the left image and a candidate disparity \(d\), compare local windows \(W\):
   \[
   C_{\text{SAD}}(x,y,d)
   =
   \sum_{(u,v)\in W}
   \left| I_L(x+u,y+v)-I_R(x+u-d,y+v)\right|.
   \]
   The best match minimizes this cost. It is simple and assumes that corresponding local patches have similar intensities.

2. **Normalized Cross-Correlation (NCC)**  
   Compare local windows by their normalized correlation:
   \[
   C_{\text{NCC}}(x,y,d)
   =
   \frac{
   \sum_{(u,v)\in W}
   \left(I_L(x+u,y+v)-\bar I_L\right)
   \left(I_R(x+u-d,y+v)-\bar I_R\right)
   }{
   \sqrt{
   \sum_{(u,v)\in W}\left(I_L(x+u,y+v)-\bar I_L\right)^2
   }
   \sqrt{
   \sum_{(u,v)\in W}\left(I_R(x+u-d,y+v)-\bar I_R\right)^2
   }
   }.
   \]
   The best match maximizes this correlation. NCC is more robust than SAD to affine intensity changes such as brightness and contrast differences.
