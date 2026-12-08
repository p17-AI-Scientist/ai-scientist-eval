We need answer. Need solve. Need be careful. We cannot tools. Need output JSON only. Let's analyze.

We have p uniform [-0.5,0.5] density 1 on support. Q families.

A: Q all centered Gaussian mean 0 variance σ>0. Min KL(q||p). KL(q||p)=∫ q log(q/p). Since p zero outside support, if q has mass outside, KL infinite unless q support inside p? p density zero on outside => log(q/0)=∞ where q>0 outside. Any Gaussian has positive mass outside [-.5,.5], so KL(q||p)=∞ for all q. Thus no q with finite. A says exists q* with KL<∞ and solves. False.

B: Q centered Gaussians, consider min KL(p||q). KL(p||q)=∫_{-0.5}^{0.5} (1) log(1/q(x)) dx (since p=1). For Gaussian q, 1/q finite on compact support positive, integral finite. For any σ? q positive everywhere, finite. KL(p||q)= -∫ log q = ∫ p log p - ∫ p log q = - E_p log q. It's finite for all σ>0. So statement "there exists q such that KL(p||q)=∞" is false. Unless note KL(p||q) with q Gaussian mean? The family all Gaussian mean 0 variance >0. p has compact support. finite yes.

C: Q all Gaussian with variance 1 (mean unrestricted). Min KL(q||p). Again q has support all real, p zero outside. For any Gaussian q, q positive outside support, so KL(q||p)=∞. No finite. False. Wait unless exact? q with mean? Any normal has tails outside, yes infinite for forward KL q||p. False.

D: Q all Gaussian variance 1 (mean μ). Consider min KL(p||q). KL(p||q)=∫ p log(p/q). For any Gaussian q variance 1, on [-.5,.5] q positive. finite for all. Existence q* solve objective? We need determine if there is a Gaussian with variance 1 minimizing KL(p||q). Since KL(p||q) = E_p[log p] - E_p[log q]. Min over μ of -E log q = 0.5 E[(x-μ)^2] + .5 log 2π + log? Let's compute. p uniform. E[(X-μ)^2]=Var + (E-μ)^2 = 1/12 + μ^2 since uniform [-.5,.5] var=1/12 mean 0. This is convex minimized at μ=0. So q*=N(0,1). finite. D true.

But check wording: "Then there exists q* in Q such that KL(p||q*) <∞ and q* solves above objective". Yes.

Need answer selected ["D"]. Need output exact JSON. Ensure no markdown? User says reply only exact content answer file. So final just JSON.