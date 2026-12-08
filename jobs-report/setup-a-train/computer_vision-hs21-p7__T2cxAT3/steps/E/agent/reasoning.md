We need answer E. Need compute residual of fundamental matrix constraint for given correspondence. Need use E from A and K. Need be careful: x1=(400,200), x2=(480,260). We need residual x2^T F x1. Hint no assemble F. Use normalized coordinates: xhat1=K^-1 x1, xhat2=K^-1 x2 same K. Then residual = xhat2^T E xhat1. But note F = K^{-T} E K^{-1}; x2^T F x1 = (K^-1 x2)^T E (K^-1 x1). Need compute.

K: f=200, cx=400, cy=300. Normalized: (u-400)/200, (v-300)/200, 1. For x1 (400,200): xhat1 = ((400-400)/200=0, (200-300)/200=-100/200=-0.5, 1). x2 (480,260): xhat2=((480-400)/200=80/200=0.4, (260-300)/200=-40/200=-0.2, 1).

E from A: [[1,2,-1],[2,0,-2],[0,2,1]].

Compute E x1hat. x1=(0,-0.5,1). E* = row1:1*0+2*(-0.5)+(-1)*1 =0-1-1=-2. row2:2*0+0*(-0.5)+(-2)*1=-2. row3:0*0+2*(-0.5)+1*1=0-1+1=0. So E x1=(-2,-2,0)^T.

Then x2hat^T dot = 0.4*(-2)+(-0.2)*(-2)+1*0 = -0.8+0.4= -0.4. So residual = -0.4 (or absolute 0.4). Need discuss scale? Since E scaled bottom-right 1. Constraint residual is x2^T F x1 = -0.4. Could also compute F and check. Need be rigorous. Maybe note perfect correspondence would zero; given not perfect. The residual maybe algebraic error? It asks compute residual of Fundamental Matrix constraint. Usually residual = x2^T F x1. We can compute using E. Need maybe mention F scale. Since E scaled bottom-right 1, F scaled accordingly. So answer -0.4. Could express as -2/5. Need check sign: yes.

But let's ensure E correct relative to x2^T E x1? Given E=[t]x R. For cameras P1=[I|0], P2=[R|t], the epipolar constraint x2^T [t]x R x1=0 if x2 in second camera coords. Yes. Check with actual 3D point? We can triangulate from correspondence maybe no perfect. But residual as computed.

Need perhaps include formula: residual r = x2^T F x1 = xhat2^T E xhat1 = -2/5. If using absolute algebraic residual |r|=2/5. The "residual" might be signed or squared. We can state signed residual and absolute.

Need produce final with markdown only.

Need consider if K inverse for pixel vector: K^-1 [u v 1]^T = [(u-400)/200, (v-300)/200, 1]^T. Yes.

Let's craft answer: K, E, normalized points, multiply. Maybe mention if F assembled would be F=K^{-T} E K^{-1}. We can also show relation. Compute E x1hat, dot. Also verify E from A is scaled bottom-right 1. Then final.

Need be mindful "You answer exam questions. Cannot run tools..." Final only answer file content. Use Markdown.