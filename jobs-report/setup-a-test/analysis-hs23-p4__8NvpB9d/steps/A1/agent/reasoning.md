We need answer in German likely. Need solve: show F not conservative on R^3. Need rigorous. Could use curl not zero. Let's compute components. F=(P,Q,R):
P= y z - log(z^2+1) sin x.
Q= x z.
R= x y + 3y + (2 z cos x)/(z^2+1).

For conservative C1 on R^3, curl zero (simply connected). Compute perhaps ∂P/∂z vs ∂R/∂x, or ∂Q/∂z vs ∂P/∂y? Let's compute.

P_z = y - (2z/(z^2+1)) sin x.
R_x = y + derivative (2 z cos x/(z^2+1)) wrt x = - 2 z sin x/(z^2+1). Wait R = xy +3y + 2z cos x/(z^2+1). R_x = y + 2z(-sin x)/(z^2+1) = y - 2z sin x/(z^2+1).
P_z = y - (2z/(z^2+1)) sin x. They match. Curl_z? ∂Q/∂x vs ∂P/∂y: Q_x = z, P_y= z match. ∂R/∂y vs ∂Q/∂z: R_y=x+3, Q_z=x. Not equal. So curl component (∂Q/∂z - ∂R/∂y?) depending. Let F=(F1,F2,F3). Curl = (∂F3/∂y - ∂F2/∂z, ∂F1/∂z - ∂F3/∂x, ∂F2/∂x - ∂F1/∂y). First = R_y - Q_z = (x+3)-x=3 ≠0. Thus nonconservative. Or line integral around loop? Simpler curl.

Need be precise: If F conservative and C1, mixed partials. Suppose F=∇φ. Then φ_y? Actually Q=φ_y = xz, R=φ_z=xy+3y+... Integrate? The mismatch R_y != Q_z means no scalar φ with mixed partial equality. Because if Q=φ_y and R=φ_z, then R_y = φ_zy = φ_yz = Q_z. But R_y=x+3, Q_z=x. Contradiction. This doesn't even need simply connected. Nice.

Need write answer to A1.md. Exact content. German. Include calculation and conclusion. Need "not conservative" means no potential. Let's craft.

Question A1 only. Provide complete answer. Could mention F C1 on R3. Assume potential φ: F=grad φ. Then F2=φ_y=xz, F3=φ_z=xy+3y+... Differentiate: ∂F3/∂y = x+3, ∂F2/∂z = x. By Schwarz, if φ twice continuously differentiable (indeed if potential then), ∂²φ/∂z∂y = ∂²φ/∂y∂z, so must equal, contradiction. Thus not conservative.

Need maybe compute F2, F3. R_y = derivative x y +3y + term wrt y = x+3. Q_z= x. term independent y. Good.

Use LaTeX. Ensure final only answer file, no markdown fence perhaps. The instructions: Reply only exact content. So final should be content. Could use heading.