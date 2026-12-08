We need answer A2. Need find lambda such that H=F+lambda G conservative. Need rigorous. Need compute curl maybe. F components: P= yz - log(z^2+1) sin x, Q=xz, R=xy+3y + 2z cos x/(z^2+1). G=(0,z,0). H=(P, xz + lambda z, R). Need conservative on R^3 likely simply connected, zero curl sufficient. Compute curl H components:
curl H = (∂R/∂y - ∂Q_H/∂z, ∂P/∂z - ∂R/∂x, ∂Q_H/∂x - ∂P/∂y).

Compute R_y = x+3 (since derivative wrt y of xy+3y is x+3, term independent y). Q_H= xz + λ z = z(x+λ). ∂Q_H/∂z = x+λ. First: x+3 - (x+λ)=3-λ. Set 0 -> λ=3.

Other components? Check independent. ∂P/∂z = y - (2z/(z^2+1)) sin x. ∂R/∂x = y + derivative of 2z cos x/(z^2+1)= y - 2z sin x/(z^2+1). Difference =0. Third: ∂Q_H/∂x = z, ∂P/∂y=z, diff 0. So λ=3. Need maybe exhibit potential? To show conservative rigorous maybe curl zero + simply connected. Or find potential. Since R^3 simply connected, C^1 vector field with curl zero conservative. Could also construct potential. Need answer exact file.

Let's solve potential for H with λ=3: H=(P, xz+3z, R). Need φ. We can find.

φ_x = P = yz - ln(z^2+1) sin x.
Integrate x: φ = xyz + ln(z^2+1) cos x + f(y,z). Since ∫ -ln(...) sin x dx = ln(...) cos x. derivative cos x is -sin x, yes.

φ_y = xz + f_y. Need = xz+3z => f_y=3z. Thus f(y,z)=3zy + g(z).

φ_z = xy + derivative ln(z^2+1) cos x wrt z + 3y + g'(z). derivative ln(z^2+1) = 2z/(z^2+1). So φ_z=xy + (2z/(z^2+1)) cos x +3y+g'(z). Need R=xy+3y+2z cos x/(z^2+1). So g'=0. φ= xyz+ ln(z^2+1) cos x +3yz + C. Wait f=3zy. Thus φ=xyz+3yz+ cos x ln(z^2+1)+C. Check φ_y = xz+3z. yes. Good.

We can show λ=3 with potential. The question only asks find λ. Rigorous: set λ=3 and provide potential verifying ∇φ=H. This proves conservative. Could mention uniqueness not needed. To answer "Finden Sie ein λ" only need one, but rigorous reasoning claim that λ=3 works. Could derive from curl and verify potential.

Need final only content A2.md. Use Markdown.