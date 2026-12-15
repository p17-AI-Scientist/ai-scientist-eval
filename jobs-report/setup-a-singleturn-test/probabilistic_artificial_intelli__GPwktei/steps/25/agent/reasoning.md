The task: select correct options about KL divergence. Let's analyze statements.

KL(q||p) = ∫ q(x) log(q(x)/p(x)) dx. It's non-negative, zero iff q=p almost everywhere. So:

A) Triangle inequality? KL is not a metric, does not satisfy triangle inequality. So false.

B) Symmetric? No, KL(q||p) != KL(p||q) generally. False.

C) Might take a negative value? No, KL ≥ 0. So false.

D) Even if KL(q||r) < ∞ and KL(p||r) < ∞, KL(q||p) might be infinite. Is that possible? Yes. Example: Suppose r has support covering both q and p. Finite KL's. But q may have support where p=0, causing KL infinite. For instance, define q puts mass on region A where p zero, but both q and p are absolutely continuous w.r.t r, so KL(q||r), KL(p||r) finite. Example discrete: r uniform on {1,2}. q puts mass only on 1, p only on 2? Then KL(q||r) = log(1/(1/2)) finite, same for p. But KL(q||p) = ∞ because p assigns zero probability to event where q is positive. So statement D true.

Thus only D is correct.

The answer JSON: {"selected": ["D"]}