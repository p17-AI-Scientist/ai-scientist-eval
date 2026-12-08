We need answer F. Need compute 3D point X given z=3 and observation x1 noise-free. Need interpret world coordinates? Important. C1=[I|0], C2=[R|t] transformations from world space to camera space. They give world? C1 identity, so first camera coordinate = world coordinates. X_z=3 likely world coordinate z=3? Need verify. Use x1=(400,200) pixel. Projection P1 as above. Need solve ray from x1 in camera1 with Z=3 (world z=3) because C1 identity. Then project into image2 using P2, compare x2=(480,260). Let's compute carefully.

K: f=200 cx=400 cy=300. x1 pixel u=400, v=200. Normalized ray: X/Z = (u-cx)/f = (400-400)/200=0. Y/Z=(v-cy)/f=(200-300)/200=-100/200=-0.5. With Z=3, X=0*3=0, Y=-0.5*3=-1.5, Z=3. Thus world X=(0,-1.5,3,1). Since C1 identity.

Project into second: C2 maps world to camera coordinates:
Camera2 coords = R X + t = [R|t] Xworld. Let's compute with X=(0,-1.5,3).

R = [[0,0,1],[0,1,0],[-1,0,0]]
R X = 
row1: 0*0+0*(-1.5)+1*3=3
row2: 0+ (-1.5)+0 = -1.5
row3: -1*0+0+0=0
Then + t = (-2,1,2):
cam2 = (3-2, -1.5+1, 0+2) = (1, -0.5, 2). Check C2 given row1 [0 0 1 -2], row2 [0 1 0 1], row3 [-1 0 0 2]. yes.

Then pixel2 = K * (Xc/Zc, Yc/Zc,1) = K*(0.5, -0.25,1). u= f*x + cx = 200*0.5+400=100+400=500. v=200*(-0.25)+300=-50+300=250. So predicted x2_hat=(500,250). Observed x2=(480,260). Reprojection residual = observed - predicted = (480-500,260-250)=(-20,10) or predicted-observed=(20,-10). Need state. "2D reprojection residual in pixels compared to x2" Could be x2 - projection. Compute vector and maybe squared norm? They say don't need norm. likely residual vector. Maybe also if using P2 directly. Need present both convention.

Need ensure z=3 in world not camera1? Since C1 identity same, okay. If plane X_z=3 world same as cam1. If they meant plane in world coordinates, C1 identity so yes.

Could there be sign issue with P2 computed? Let's verify P2 formula and projection. P2 = K [R|t]. We computed earlier:
K * [R|t]:
K = [[200,0,400],[0,200,300],[0,0,1]]
Multiplication row1: 200*row1 of [R|t] + 400*row3? Wait K row1 = [200,0,400]. It multiplies columns of [R|t]. Actually row1 = 200*row1_M + 0*row2_M + 400*row3_M. M row1 = [0,0,1,-2]; row3=[-1,0,0,2]. 200*[0,0,1,-2] +400*[-1,0,0,2] = [ -400,0,200,-400+800=400]. yes.
row2 = 0*row1 +200*row2 +300*row3 = [0,200,0,200]+[-300,0,0,600]=[-300,200,0,800]. row3 = row3_M=[-1,0,0,2]. yes.
Project X=(0,-1.5,3,1):
P2X:
row1: -400*0+0*(-1.5)+200*3+400*1 = 600+400=1000.
row2: -300*0+200*(-1.5)+0*3+800= -300+800=500.
row3: -1*0+0+0*3+2=2.
u=1000/2=500, v=500/2=250. correct.

Now residual. In exam maybe they want "2D reprojection residual in pixels compared to x2" = x2 - x2_hat = (-20,10), squared error 500 pixel^2. But "don't need to compute norm" suggests maybe just vector, but could compute squared? They say don't need to compute the norm, so provide vector and optionally squared norm. Need answer file only.

Need ensure rigorous reasoning. We'll write concise. Include homogeneous.

Potential subtlety: "its observation x1 in image I1 is noise-free" means reconstruct point by backprojecting x1 and intersecting with plane z=3. We did. Then project to image2. Compare.

Could there be "residual in pixels compared to x2" maybe from observed x2 to projected point: r = x2 - pi(P2 X) = (-20,10). Some define residual = projected - observed. We can clarify.

Let's compose final.