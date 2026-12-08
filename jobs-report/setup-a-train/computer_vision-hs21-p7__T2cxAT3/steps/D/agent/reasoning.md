We need answer D only. Need projection matrices for two images. Context C1=[I|0] given. C2=[R|t] given. Projection matrices? There is ambiguity: camera projection matrices P = K [R|t] mapping world homogeneous to pixel. They gave C1 and C2 as transformations world to camera space. "Write down projection matrices for two images." Need include intrinsics. Thus P1=K[I|0], P2=K[R|t]. K same. Need compute. Let's compute carefully.

K = [[200,0,400],[0,200,300],[0,0,1]].

C1 = [I|0] = 3x4:
[[1,0,0,0],[0,1,0,0],[0,0,1,0]].

P1=K C1 = K*[I|0] = [[200,0,400,0],[0,200,300,0],[0,0,1,0]]. Because K times first 3 columns = K, last zero. Yes.

C2 = [[0,0,1,-2],[0,1,0,1],[-1,0,0,2]].

P2=K C2. Compute.

K*C2: Rows:
Row1 K row1 [200,0,400] dot columns? Let's multiply:
C2 rows:
r1 = [0,0,1,-2]
r2 = [0,1,0,1]
r3 = [-1,0,0,2]

P2 row1 = 200*r1 + 0*r2 + 400*r3 = [200*0 +400*(-1), 200*0+400*0, 200*1+400*0, 200*(-2)+400*2] = [-400, 0, 200, -400+800=400].
Row2 = 0*r1 +200*r2 +300*r3 = [0 +300*(-1), 200*1 +0, 0+0, 200*1+300*2] = [-300, 200, 0, 200+600=800].
Row3 = 0*r1+0*r2+1*r3 = r3 = [-1,0,0,2].
So P2 = [[-400,0,200,400],[-300,200,0,800],[-1,0,0,2]].

Check maybe scale sign? Usually P = K [R|t] with t as in C2. Yes.

Need discuss that C1,C2 are world-to-camera, P maps homogeneous world X to pixel x ~ P X. If world coordinates are camera 1 coordinates, P1 as above. P2 using given transform. Include derivation.

Need exact file content. Only answer D? User says problem includes A-C earlier but now asks D. The instruction "Write your complete answer to /app/answers/D.md" We reply only content. Need Markdown. Could include final boxed matrices.

Need ensure no extra mention of earlier. Let's craft concise rigorous.

Potential nuance: If principal point center and focal length, K as earlier. Projection matrix P = K [R|t]. Since C1=[I|0], P1=K[I|0]. C2 = [R|t] given. We compute. Maybe they might ask "projection matrices" in Hartley-Zisserman terms as 3x4. We can mention if omitting intrinsics, camera matrices are C1,C2; but full projection matrices to pixels are below. Since question likely expects P1=K[I|0], P2=K[R|t]. Let's include both statement.

Let's produce final.