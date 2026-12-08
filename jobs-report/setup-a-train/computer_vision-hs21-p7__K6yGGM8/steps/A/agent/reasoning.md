We need answer A only. Need compute essential matrix given C1=[I|0], C2=[R|t] from world to camera. Need E such that x2^T E x1 =0 for normalized coords. Need scale bottom right corner 1. Need careful conventions. C2 = [R|t], maps world X to camera X2 = R X + t. C1 X = X (since camera1 world). For camera1, ray X = λ x1 (normalized). In camera2: x2 ∝ R (λ x1) + t. Epipolar: x2^T [t]_x R x1 = 0? Let's derive. X2 = R X1 + t. Vector between camera centers? Standard E = [t]_x R for X2^T E X1=0 if X2 = R X1 + t. Check: X2 - t = R X1. (X2 - t) and? Epipolar plane: X2 vector from camera2 center to point, camera2 center relative to camera1? Let's derive using coplanarity: X2^T t × (R X1)? Actually X2 = R X1 + t. Then R X1 = X2 - t. t, X2, R X1 coplanar: X2 · (t × R X1)=0? Compute X2^T [t]_x R X1 = X2^T (t × R X1). Since X2 = R X1 + t. (R X1+t)^T(t×R X1)= (R X1)^T(t×R X1)+t^T(t×R X1)=0. Yes E=[t]_x R. So use t vector as given? C2 matrix [R|t] with R =
[[0,0,1],[0,1,0],[-1,0,0]], t = [-2,1,2]^T. Yes.

Compute E = [t]_x R. [t]_x = [[0,-t_z,t_y],[t_z,0,-t_x],[-t_y,t_x,0]]
t=(-2,1,2):
[[0,-2,1],[2,0,2],[-1,-2,0]]? Check: [t]_x = [[0,-tz,ty]=[0,-2,1], [tz,0,-tx]=[2,0,2], [-ty,tx,0]=[-1,-2,0]].

Multiply by R:
R columns: c1=(0,0,-1), c2=(0,1,0), c3=(1,0,0).
E col1 = [t]x * c1 = [t]x*(0,0,-1) = - third column of [t]x = - (1,2,0) = (-1,-2,0). Wait third column of [t]x: row: [1,2,0]^T? Let's list [t]x = 
0 -2 1
2 0 2
-1 -2 0
third column = (1,2,0). negative = (-1,-2,0). yes.
col2 = [t]x*(0,1,0)= second col = (-2,0,-2).
col3 = [t]x*(1,0,0)= first col = (0,2,-1).
So E = [[-1,-2,0],[-2,0,2],[0,-2,-1]]? Wait arrange columns: col1 (-1,-2,0), col2(-2,0,-2), col3(0,2,-1). Matrix rows:
row1: -1, -2, 0
row2: -2, 0, 2
row3: 0, -2, -1
Yes.

But need scale bottom right = 1. Bottom right E[2,2] = -1. Multiply by -1: E_scaled = [[1,2,0],[2,0,-2],[0,2,1]]? Wait multiply all by -1: row1 [1,2,0], row2 [2,0,-2], row3 [0,2,1]. Bottom right 1. Need verify sign with x2^T E x1=0 perhaps scaled sign flips not matter. They ask compute E so that perfect correspondence x2^T E x1=0. Both scaled valid? Since zero, scale arbitrary. They specify bottom right 1. If both signs, bottom right determines unique. Our E_scaled. Need ensure no transpose/coordinate confusion. Let's double-check using normalized points? They ask compute Essential matrix from poses; x points given maybe not needed? It says perfect correspondence. Need maybe use given correspondence to resolve scale/sign? Bottom right 1 already. But check if given x1/x2 actually correspond under E_scaled? Could be a distractor or maybe use to validate/choose sign? Since sign cannot be resolved via zero. Let's test normalized coordinates.

K = [[f,0,cx],[0,f,cy],[0,0,1]] = [[200,0,400],[0,200,300],[0,0,1]]. x1 pixel (400,200). normalized xhat1 = K^{-1}(u,v,1) = ((u-cx)/f,(v-cy)/f,1)=((0)/200,( -100)/200,1)=(0,-0.5,1).
x2 pixel (480,260): ((480-400)/200=0.4, (260-300)/200=-0.2,1)=(0.4,-0.2,1).

Compute x2^T E_scaled x1. E_scaled [[1,2,0],[2,0,-2],[0,2,1]].
E x1 = [1*0+2*(-0.5)+0= -1, 2*0+0*(-.5)+(-2)*1=-2, 0+2*(-.5)+1*1=0].
x2 dot =0.4*(-1)+(-0.2)*(-2)+1*0 = -0.4+0.4=0. Great. So correspondence consistent. Nice.

Need write complete answer Markdown to /app/answers/A.md. Only exact content. Need maybe include derivation, matrix, scale. The instruction: "Reply only with exact content of answer file..." So final should be markdown.

Need be rigorous. Include K maybe normalized coordinates, E formula. Need mention C2 R, t extraction, cross product matrix. Compute. Scale bottom right. Possibly mention using homogeneous normalized image coords.

Potential subtlety: Given C2 = [R|t] maps world to camera. We derive E=[t]×R. Need ensure row/col convention. We can explain.

Let's craft concise but complete.

Need maybe include that I verified with x normalized. Let's compute matrix step carefully.

C2 =
[[0,0,1,-2],
 [0,1,0,1],
 [-1,0,0,2]]
Thus R =
[[0,0,1],
 [0,1,0],
 [-1,0,0]]
t=(-2,1,2)^T.

[t]_x =
[[0,-2,1],
 [2,0,2],
 [-1,-2,0]].

E0 = [t]_x R:
Matrix multiplication:
row1: (0, -2, 1) times R columns? Let's recompute to avoid mistakes. R rows:
r1=(0,0,1)
r2=(0,1,0)
r3=(-1,0,0)
[t]x * R entries:
a11=0*0+(-2)*0+1*(-1)=-1
a12=0*0+(-2)*1+1*0=-2
a13=0*1+(-2)*0+1*0=0
a21=2*0+0*0+2*(-1)=-2
a22=2*0+0*1+2*0=0
a23=2*1+0*0+2*0=2
a31=-1*0+(-2)*0+0*(-1)=0
a32=-1*0+(-2)*1+0*0=-2
a33=-1*1+(-2)*0+0*0=-1. yes.

Bottom right -1. Multiply by -1:
E =
[[1,2,0],
 [2,0,-2],
 [0,2,1]]
Check.

Now final answer.