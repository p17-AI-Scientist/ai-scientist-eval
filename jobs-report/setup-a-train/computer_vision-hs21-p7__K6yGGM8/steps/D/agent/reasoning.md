We need answer D. Need consider projection matrices for two images. They gave C1=[I|0], C2=[R|t] as world-to-camera transforms. Projection matrices? Ambiguity: In CV, projection matrix P = K [R|t] mapping world homogeneous to image homogeneous. They may ask "Write down projection matrices for two images." Since context gives camera poses C1,C2 as transformations from world to camera. Need include intrinsics. Thus P1=K [I|0], P2=K [R|t]. Need write numeric. K as above. Compute K [I|0] = [K | 0] = 3x4:
[[200,0,400,0],
 [0,200,300,0],
 [0,0,1,0]].

For P2 = K [R|t] with R,t from C2. Need multiply K by 3x4 [R|t] = C2 = [[0,0,1,-2],[0,1,0,1],[-1,0,0,2]]. Compute K * C2 (3x3 K times 3x4). Let's compute.

M = [R|t] rows:
r1=[0,0,1,-2]
r2=[0,1,0,1]
r3=[-1,0,0,2]

K = [[200,0,400],[0,200,300],[0,0,1]].

K*M row1 = 200*r1 + 0*r2 +400*r3 = [200*0 +400*(-1), 200*0+0, 200*1+0, 200*(-2)+400*2] = [-400,0,200,-400+800=400]. Wait check first entry: 200*r1[0]=0; 400*r3[0]=400*(-1)=-400 yes. Second: 200*r1[1]=0; 400*r3[1]=0. Third: 200*r1[2]=200*1=200; 400*r3[2]=0. Fourth: 200*(-2)=-400; 400*2=800 =>400.

Row2 = 0*r1 +200*r2 +300*r3 = [200*0 +300*(-1), 200*1+300*0, 200*0+300*0, 200*1+300*2] = [-300,200,0,200+600=800].

Row3 = 0*r1+0*r2+1*r3 = [-1,0,0,2].

So P2 = [[-400,0,200,400],[-300,200,0,800],[-1,0,0,2]]. Need verify maybe P2 = K [R | -R C]? But C2 given as [R|t] world-to-camera; t is translation. Standard projection x = K (R X + t). Yes P = K [R|t]. Check if t corresponds to -R C? They gave C2 = [R|t] with t = (-2,1,2)^T. So okay.

Could also mention if "projection matrices" means camera matrices C1,C2? But they already gave C1,C2. They likely want P1=K [I|0], P2=K[R|t]. Need rigorous. Include shape 3x4.

Also note C1=[I|0] not exactly K? Projection matrix includes K. We can state.

Need final only content for /app/answers/D.md. No extra. Ensure Markdown.