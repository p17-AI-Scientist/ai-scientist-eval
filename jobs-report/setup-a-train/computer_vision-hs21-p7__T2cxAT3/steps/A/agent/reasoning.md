We need answer only file content. Need solve. Need be careful essential matrix convention. Given C2=[R|t] world to camera. For point X in world, x1 ~ K [I|0] X, x2 ~ K [R|t] X. Standard essential for X2^T E X1=0 with normalized coords? Need derive.

Let camera1 coords X1 = X (since pose I,0). Camera2 coords X2 = R X1 + t. Corresponding rays directions x1_norm ~ X1, x2_norm ~ X2. Coplanarity: X2^T (t × R X1) =0? Since X2=R X1+t. X2 · (t × R X1) = (R X1+t)·(t×R X1)= t·(t× R X1)=0. So x2_norm^T [t]_× R x1_norm =0. Thus E=[t]_× R (depending convention). Need compute using normalized coordinates. They ask compute E so xhat2^T E xhat1=0. Ambiguity hat maybe normalized homogeneous? They used \hat{x} maybe normalized camera coordinates? Context says x1=(400,200) pixel and compute essential. Need convert to normalized coordinates using K. Actually E relates normalized image coordinates: \bar{x}_2^T E \bar{x}_1=0. If using pixel coords, fundamental F=K2^{-T} E K1^{-1}. The question likely expects compute E from R,t only, scale bottom right 1. Need compute t and R from C2 matrix. C2 = [R|t] rows:
[0 0 1 | -2
 0 1 0 | 1
 -1 0 0 | 2]
Thus R = [[0,0,1],[0,1,0],[-1,0,0]], t=(-2,1,2)^T. Need E=[t]_× R perhaps sign. Compute.

t cross matrix:
[t]_× = [[0, -t3, t2],[t3,0,-t1],[-t2,t1,0]] = [[0,-2,1],[2,0,2],[-1,-2,0]] since t=(-2,1,2): -t3=-2; t2=1; t3=2; -t1=2? Wait row2: [t3,0,-t1]=[2,0,-(-2)=2]. row3 [-t2,t1,0]=[-1,-2,0]. yes.

Multiply A=[t]x with R:
R columns? R = 
row1 (0,0,1)
row2 (0,1,0)
row3 (-1,0,0)

Compute A R:
A rows:
r1 [0,-2,1]
r2 [2,0,2]
r3 [-1,-2,0]

R columns c1=(0,0,-1)^T, c2=(0,1,0), c3=(1,0,0).

A*c1: r1·c1 = (0*0)+(-2*0)+(1*-1)=-1. r2:2*0+0+2*-1=-2. r3:-1*0+-2*0+0=0. col1=(-1,-2,0)
A*c2: r1 dot (0,1,0)=-2. r2=0. r3=-2. col2=(-2,0,-2)
A*c3: r1=1, r2=2, r3=-1. col3=(1,2,-1)
So E = [[-1,-2,1],[-2,0,2],[0,-2,-1]]? Let's verify matrix row form: first row entries from each col: [-1,-2,1]; second [-2,0,2]; third [0,-2,-1]. Bottom right -1. Scale so bottom right 1 => multiply by -1:
E = [[1,2,-1],[2,0,-2],[0,2,1]].
Need check orientation sign and convention. Let's derive with normalized coordinates and exact.

Check with corresponding pixel points? Given points maybe should satisfy epipolar? Let's compute normalized x1, x2 using K. K likely [[f,0,cx],[0,f,cy],[0,0,1]] = [[200,0,400],[0,200,300],[0,0,1]]. Pixel (400,200): normalized: (x-cx)/f=0; (y-cy)/f=(200-300)/200=-0.5. x1n=(0,-0.5,1). x2 pixel (480,260): ((480-400)/200=0.4, (260-300)/200=-0.2). x2n=(0.4,-0.2,1). Compute x2^T E x1 with E as above. E*x1: row1:1*0+2*(-0.5)+(-1)*1=-1-1=-2. row2:2*0+0*(-0.5)+(-2)*1=-2. row3:0+2*(-0.5)+1*1=-1+1=0. Dot x2: 0.4*(-2)+(-0.2)*(-2)+1*0=-0.8+0.4=-0.4 not zero. So given points not perfect? They said "for a perfect correspondence (hat x1,hat x2)" maybe x are pixel but not perfect? Need compute E independent. But if using convention opposite, E? x2^T (-E) x1 = 0.4? Still not zero. Given points don't satisfy due maybe not perfect or they are not actual correspondence? Hmm.

Maybe "hat x" means homogeneous pixel coordinates and they ask compute E? But essential matrix from camera params. Maybe they expect use given correspondence? Wait context says images contain two corresponding keypoints x1 and x2. Then Question A compute Essential Matrix E so that for perfect correspondence (hat x1,hat x2), xhat2^T E xhat1=0. Might be need use known C1,C2 to compute E from relative pose, not from points. But then given correspondence may be used in later B? Yet problem only asks A. Need answer.

Need consider C2 as transformation from world to camera, but E relates rays. Need normalized image coordinates. They might refer \hat{x} as calibrated coordinates. If they wanted pixel coords, they'd ask fundamental matrix. The term Essential matrix and hat likely normalized. We can state normalization.

Need scale bottom right 1. Our E bottom right after scaling +1 as [[1,2,-1],[2,0,-2],[0,2,1]].

Need verify signs with convention. Let's derive again meticulously using homogeneous coordinates and K. Relative camera pose: X2 = R X1 + t. Projection in c1: p1 = K X1 (or K [I|0] Xw). c2: p2=K X2 = K(RX1+t). Epipolar plane: all X1, t, X2. Condition for X2 (vector from C2 to point in C2 coords) and vector from C2 to C1? Need be careful. Standard Longuet-Higgins: x2^T [t]_x R x1 =0 when x2 coordinates in second camera and x1 in first, with transformation x2=R x1+t? Let's verify with simple geometry.

Take camera1 origin C1=(0,0,0) coords. Camera2 origin position in camera1 coords? X2=R X1 + t. In camera2 coords origin 0 => R X1+t=0 => X1=-R^T t. Thus C2 position in cam1 = -R^T t. For a point X in cam1, ray from C2 in cam2 coordinates? X2=R X+t. The vector from C2 to point in cam1 coords = X - (-R^T t)=X+R^T t. In cam2 coords = R(X+R^T t)= R X + t = X2. So yes X2 vector from C2. Vector C2->C1? From C2 to C1 = 0 - (-R^T t)=R^T t in cam1; in cam2 coords R R^T t=t. Coplanarity: X2, t, R X? Actually ray from C2 to point = X2, and from C2 to C1 = t (in cam2 coords). The first ray direction from C1 to point in cam2 coords = R X (since point relative to C1). So vectors t, X2, R X coplanar. Condition X2 · (t × R X)=0. So x2^T [t]_x R x1=0. Good.

Our computation [t]_x R. Let's recompute using formula maybe E=[t]_x R.

t=(-2,1,2). [t]_x = [[0,-2,1],[2,0,2],[-1,-2,0]].

R = [[0,0,1],[0,1,0],[-1,0,0]].

Calculate product manually:
E_11 = row [0,-2,1] dot col1 [0,0,-1] = -1.
E_12 = row [0,-2,1] dot col2 [0,1,0] = -2.
E_13 = row [0,-2,1] dot col3 [1,0,0] = 1.
E_21 = [2,0,2] dot col1 = -2.
E_22 = [2,0,2] dot col2 =0.
E_23 = [2,0,2] dot col3 =2.
E_31 = [-1,-2,0] dot col1=0.
E_32 = [-1,-2,0] dot col2=-2.
E_33 = [-1,-2,0] dot col3=-1.
Matrix [[-1,-2,1],[-2,0,2],[0,-2,-1]]. Multiply -1: [[1,2,-1],[2,0,-2],[0,2,1]]. Bottom right 1.

If someone uses E=R [t]_x? Standard depending convention. Let's see with x2^T E x1. Alternative if x2=R x1+t and define E = R [t]_x? Condition? We derived [t]_x R. Some conventions use E=R [t]_x if equation x1^T E x2=0. Since x2^T E x1, must [t]_x R. Good.

Need mention scale ambiguity: multiplying entire matrix by -1 to make bottom right 1. If bottom right zero? Here not.

Need maybe compute using normalized coordinates? Since E doesn't depend on K except F. They ask compute Essential Matrix, so only R,t. Could include normalized points conversion. Given focal/principal maybe for later? They included image size and intrinsics maybe because they expect use correspondences? But essential matrix from C1,C2 independent of intrinsics. Why give image size and principal? Maybe because x1,x2 are pixel coordinates and \hat x denotes homogeneous pixel? Wait "Compute Essential Matrix E so that, for a perfect correspondence (\hat x1, \hat x2), \hat x2^T E \hat x1=0." If x is pixel homogeneous, E cannot be essential unless K=I. Maybe they use hat for homogeneous (not normalized), and want fundamental pseud? But they explicitly Essential Matrix. They provide intrinsics, likely need convert pixel to normalized. But E itself not K. Maybe the given keypoints can be used to disambiguate sign? But sign fixed by bottom right. Points not perfect. Could be a trap: use camera poses. They gave intrinsics and points for later? Only A in prompt. Maybe original had multiple parts but here only A. We answer A only.

Need provide rigorous reasoning as in exam. We can include derivation and final.

Need ensure Markdown content. We need not mention file path? We should output exact content of A.md. We can include headings.

Let's craft final answer concise but rigorous. Include normalized coordinates formula, relative pose, skew, product, scaling. Maybe note convention.

Potential nuance: Camera pose C2 = [R|t] given as transformations from world to camera. R might be orthonormal? Check R:
[[0,0,1],[0,1,0],[-1,0,0]]. determinant? Expand: 0 -0 +1*det[[0,1],[-1,0]]=1. Orthogonal yes. t=(-2,1,2).

Need maybe compute C2 camera center in world? Could be used. But E from R,t.

Let's check if they expect t as translation in C2 = C2 - C1? Since C2 matrix t is position? The matrix [R|t] world to camera: X_c2=R X_w + t. The camera center C2 in world = -R^T t. Here -R^T t. Compute R^T = [[0,0,-1],[0,1,0],[1,0,0]]. R^T t = [[0,0,-1],[0,1,0],[1,0,0]]*(-2,1,2)^T = (0* -2 +0*1 + -1*2=-2; 1; -2+? row3 [1,0,0] dot = -2). So R^T t=(-2,1,-2). C2=-R^T t=(2,-1,2). Baseline from C1 origin to C2 = (2,-1,2). But in formula E uses t not baseline? We used t=(-2,1,2) which equals -baseline. There is sign ambiguity; scaling bottom right may be affected. Standard formula E=[t]_x R with x2=R x1+t. t is translation mapping cam1 to cam2, not C2 world. Here t=(-2,1,2). Baseline in cam1 coordinates = -R^T t=(2,-1,2). In cam2 coordinates baseline direction from C2 to C1 = t=(-2,1,2). We used t. Good.

Let's verify epipolar line for a point generated by a world point. Choose X1 cam coords. X2=R X1 + t. Then x2^T [t]x R x1 = (R x1 +t)^T [t]x R x1 = x1^T R^T [t]x R x1 + t^T [t]x R x1. First term zero because R^T[t]xR skew, x^T skew x=0. Second t^T skew? t^T [t]x =? [t]x^T t =0, but t^T [t]x? Since [t]x^T=-[t]x, t^T [t]x = - ([t]x t)^T? Actually [t]x t=0 so t^T [t]x =? row vector t^T A. t^T [t]x = - ( [t]x t)^T =0. yes. So condition. Good.

Need possibly mention if using opposite convention E' = R[t]x, it would be negative? Let's compute R[t]x perhaps. R[t]x =? Scale maybe different? Let's see if bottom right. R[t]x:
R rows [0,0,1] times A = row3 of A [-1,-2,0]; row2 [0,1,0] times A = row2 [2,0,2]; row1? Actually R*row? Matrix multiplication R A:
Row1 (0,0,1) -> third row A = [-1,-2,0].
Row2 (0,1,0) -> second row A = [2,0,2].
Row3 (-1,0,0) -> - first row A = [0,2,-1].
Bottom right -1. Scale -1 -> [[1,2,0],[-2,0,-2],[0,-2,1]]? Let's compute scale: R A = [[-1,-2,0],[2,0,2],[0,2,-1]]. multiply -1 = [[1,2,0],[-2,0,-2],[0,-2,1]]. Different. Which one is correct for x2^T E x1? We established [t]xR. The problem phrase "so that xhat2^T E xhat1=0" dictates [t]xR. Good.

Need maybe include K used? Essential E acts on normalized coordinates. If raw pixel homogeneous were called \hat x, then to check use F. But answer E is independent. Could note with pixel coordinates the condition would use F=K^{-T} E K^{-1}; but not necessary.

Let's craft final with equations.

Need answer file only. Since final answer should be content. Use Markdown with LaTeX.

Let's produce.