We need answer in German likely. Need solve Problem A1: show F not conservative on R^3.

F = ( y z - log(z^2+1) sin x, x z, x y + 3 y + (2 z cos x)/(z^2+1) ).

Need show not conservative. For vector field on R^3 simply connected, conservative iff curl zero. Compute curl maybe not zero. Need be careful.

Notation P= yz - ln(z^2+1) sin x
Q= xz
R= xy+3y + 2z cos x/(z^2+1).

Curl = (R_y - Q_z, P_z - R_x, Q_x - P_y).

Compute:
R_y = x +3 (since derivative wrt y of xy =x, 3y=3, last no y). Actually R = xy + 3y + ... => R_y = x+3.
Q_z = x (since Q=xz). Thus first = (x+3)-x=3.

Second R_x: derivative of xy+3y = y. derivative of 2z cos x/(z^2+1) wrt x = 2z(-sin x)/(z^2+1)= -2z sin x/(z^2+1). So R_x = y - 2z sin x/(z^2+1).

P_z: derivative yz = y; derivative -ln(z^2+1) sin x wrt z = -(2z/(z^2+1)) sin x. So P_z = y - 2z sin x/(z^2+1). Thus second zero. Third Q_x = z. P_y = z. zero. Curl = (3,0,0) ≠0. Therefore not conservative. Need explain if conservative then curl zero. Since F C^1 and if F=∇f then curl ∇f=0 (components second partials equal) or line integral.

Need answer in Markdown, perhaps German. Ensure exact file content. The prompt: Reply only with exact content of answer file. We can write Markdown. Need maybe mention contradiction. Since curl nonzero suffices. But note domain R^3 is simply connected but no need use converse; only necessary condition.

Need ensure no mistakes. Let's formulate concise but rigorous.

Potential issue: curl convention. Let F=(F1,F2,F3). If conservative, ∇×F=0. Compute.

Let's write all details:
F_1=yz - ln(z²+1) sin x
F_2=xz
F_3=xy+3y + 2z cos x/(z²+1)

curl:
(∂F3/∂y - ∂F2/∂z, ∂F1/∂z - ∂F3/∂x, ∂F2/∂x - ∂F1/∂y)
= ((x+3)-x, (y - 2z sin x/(z²+1)) - (y - 2z sin x/(z²+1)), z-z)
= (3,0,0) ≠ (0,0,0).

Thus not conservative.

Need maybe show F is C1 on R^3? It is. A conservative field has vanishing curl. Since curl nonzero, not conservative. Could also line integral around loop, but curl works.

Need final only markdown. Use German.