We need answer A4. Need compute line integral F along gamma. We know F = H - 3G? Since H=F+3G, so F=H-3G. H conservative with potential g. Integral F·ds = integral H·ds -3 integral G·ds = g(end)-g(start) -3 ∫ G·γ' dt. G=(0,z,0), so G(γ(t))=(0,e^{t^2},0), dot γ' = e^{t^2} * y'(t) = e^{t^2} * derivative e^{-t^2} = e^{t^2} * (-2t e^{-t^2}) = -2t. Integral 0 to1 -2t dt = -1. Then -3 * (-1)=+3. Need compute potential difference.

γ(t) = (x,y,z) = (π cos(100πt)/2, e^{-t^2}, e^{t^2}). Endpoints: t=0: cos0=1 => x=π/2, y=1, z=1. t=1: cos(100π)=cos even multiple π? 100π, cos=1. So x=π/2 again, y=e^{-1}, z=e. Thus g = y z (x+3)+ log(z^2+1) cos x.

Need g(1)-g(0). At both x=π/2, cos x=0, log term vanishes. z*y? At t=0: y=1,z=1, x+3=π/2+3 => g0=1*1*(π/2+3)=π/2+3. At t=1: y=e^{-1}, z=e, product yz = e^{-1}*e=1. So g1=1*(π/2+3)=same. Difference 0. Then integral F = 0 +3 =3. Check orientation? Integral G = ∫ G(γ) · γ' = ∫ (0,z,0)·(x',y',z') = ∫ z y' = ∫ e^{t^2} * (-2t e^{-t^2}) = ∫ -2t = -1. F=H-3G, ∫F=∫H -3∫G = 0 -3(-1)=3. Yes.

Need present rigorous. Could also compute direct? Use decomposition and potential. Need mention H=F+3G with λ=3, so F=H-3G. Potential g. Compute line integrals. Need carefully show g endpoints equal. Let's craft final answer only content A4.md. Use Markdown. Ensure exact.

Potential g from A3: yz(x+3)+log(z^2+1)cos x. Along gamma:
x(t)=π/2 cos(100πt). At t=0 and 1 cos=1, so x=π/2. Therefore cos x = cos(π/2)=0. Also yz = e^{-t^2} e^{t^2}=1. Actually for all t yz=1. Thus g(γ(t)) = x(t)+3? Wait yz=1 always! Since y=e^{-t^2}, z=e^{t^2}, product=1. Then g(γ(t)) = 1*(x+3)+0 = π/2 cos(100πt)+3. Endpoints same. Difference 0. Nice. But wait g(γ(1)) = x+3 same. Yes.

Then ∫H =0 due conservative and closed? gamma endpoints equal? x endpoints same, y,z differ but g endpoints same because yz=1. Yes.

Then compute ∫G. Need perhaps explain γ'(t)=(-50π^2 sin(100πt), -2t e^{-t^2}, 2t e^{t^2}). Then G(γ(t))=(0,z(t),0)=(0,e^{t^2},0). Dot = -2t. Integral = -1. Then final 3.

Need note F = H - 3G. Since H=F+3G. Good.

Final content.