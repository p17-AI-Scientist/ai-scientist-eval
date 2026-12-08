We need answer C only. Need parse notation: Y ~ Exp(p) likely parameter p? They use p? Earlier lambda. Need prove equivalence for nonnegative continuous density: exponential iff memoryless survival property P[Y>s]=P[Y>s+t | Y>t] for s,t>=0.

Need rigorous proof both directions. Need address if "Exp(p)" parameter convention perhaps p? In problem context λ=-log .95. Here Exp(p) maybe density p e^{-px}? Or rate p. Need state.

Need prove necessity easy survival e^{-λ s}. Sufficiency: assume continuous density, values R_+. Let F, survival S(t)=P(Y>t). Memoryless: S(s)=P(Y>s+t | Y>t)=S(s+t)/S(t) if S(t)>0, for all s,t≥0. Need be careful t can have S(t)=0 (if bounded support) then conditional undefined. The statement likely for all s,t in R_+. If S(t)=0, condition problematic. We can restrict t such that S(t)>0. Since density continuous and nonnegative; S continuous and nonincreasing. Need show exponential. If support finite? Memoryless for all t with S(t)>0 implies no finite upper bound? Let's examine.

Equation S(s+t)= S(s)S(t) for all s,t≥0 with S(t)>0. Since S(0)=1. If S(t0)=0 for some t0, then because support R+ and density perhaps? Memoryless for t<t0? Need derive contradiction? If S(t0)=0, take s,t with t<t0 and s+t>t0: S(s) = S(s+t)/S(t)=0/S(t)=0 for all s > t0 - t. Let s→? yields S(u)=0 for all u>0 as t can approach t0? Let's see if S(t0)=0. For any u>0, choose t<t0 with t< t0? Need s=u? equation P[Y>u]=P[Y>u+t|Y>t] = S(u+t)/S(t). If choose t such that u+t > t0, numerator 0, denominator >0, gives S(u)=0. Since can choose t in (max(0,t0-u), t0) with S(t)>0 (if t0 first zero? S right-continuous and S(t)>0 for t<t0). For any u, if u>0, pick t between max(0,t0-u) and t0, gives S(u)=0. Then P(Y=0)? For u→0, S(0)=1 contradiction (since S(u)=0 for all u>0 but S(0)=1 possible atom at 0? But continuous density no atom. Actually survival S(0)=P(Y>0)=1 for R_+ continuous nonnegative, but if S(u)=0 for all u>0 then distribution atom at 0; not continuous density). This contradicts density. So cannot S(t0)=0 for finite t0. Thus S(t)>0 for all t≥0. Or can note exponential distribution support unbounded; if property holds, no finite endpoint.

Then functional equation S(s+t)=S(s)S(t). S nonnegative, nonincreasing, S(0)=1, not zero, and continuous (since density). Standard: define g(t)=log S(t), continuous, g(s+t)=g(s)+g(t), g(0)=0, g nonincreasing. Continuous Cauchy on R_+ gives g(t)=ct. Since S≤1, c≤0. Let c=-λ, λ≥0. For actual density need λ>0? If λ=0 then Y=0 a.s. not density? If S(t)=1 for all t means Y=0 a.s., no continuous density (unless degenerate not density). Thus λ>0. Then S(t)=e^{-λt}; hence CDF F(t)=1-e^{-λt}, density f(t)=λ e^{-λt}. Y~Exp(λ). Need map p: if Exp(p) means rate p. Use p.

Need also handle t=0 conditioning P[Y>s|Y>0]=P[Y>s], okay.

Need show continuity of S from continuous density: S(t)=∫_t∞ f(u)du, so S continuous. If density continuous on R+ and integrable. Need maybe extended? fine.

Need perhaps mention property for all s,t∈R+ includes t=... If S(t)=0 conditional not defined; but with equivalence should include only conditioning events positive probability. In exam, standard assumes memoryless for t with P(Y>t)>0. To be rigorous mention.

Could also prove using ratio and integrating? Functional equation easiest. Need not overdo. Desired final exact content. Since we only answer C, output markdown file content. Need ensure not include A/B. The instruction says reply exact content of answer file. We'll produce markdown.

Need decide notation: They wrote Exp(p). Earlier Exp(lambda). I can state parameter p>0 with survival e^{-p t}. If their Exp(p) parameter maybe p? We'll use p.

Let's craft rigorous proof:

Let S(t)=P[Y>t]. Y has continuous density f on R_+ (f≥0 continuous, ∫=1). Hence S(0)=P(Y>0)=1, S continuous, nonincreasing, S(t)>0 for all t? Not necessarily if compact support. Need in sufficiency show. I should include lemma.

Necessity:
Assume Y~Exp(p), p>0, so S(t)=e^{-pt}. For s,t≥0 with S(t)>0,
P[Y>s+t | Y>t]=S(s+t)/S(t)=e^{-p(s+t)}/e^{-pt}=e^{-ps}=S(s)=P[Y>s].
Thus.

Sufficiency:
Assume memoryless. Let T={t≥0:S(t)>0}. Since S(0)=1 and S continuous, T is interval [0,a) or [0,a] with a possibly ∞. First show a=∞. Suppose a<∞. Then S(a)=0? Need depending interval. Since continuous and if S(t0)=0 at finite. Let t0=inf{t:S(t)=0}. Then S(t0)=0 by continuity. For 0≤t<t0, S(t)>0. For any u>0 choose t ∈ (max{0,t0-u}, t0). Then u+t>t0 so S(u+t)=0. Memoryless with this t gives
S(u)=P(Y>u)=P(Y>u+t | Y>t)=S(u+t)/S(t)=0.
Thus S(u)=0 for every u>0. This implies P(Y>0)=lim? Actually if S(u)=0 for all u>0, then for any ε>0, P(Y>ε)=0. Since continuous distribution? P(Y=0)=lim_{ε↓0} P(Y≤ε)? Let's compute using density: P(Y≤ε)=∫_0^ε f→0 if continuous bounded? Since f continuous at 0 but f may? continuous finite, yes ∫0^ε f→0. But if P(Y>ε)=0 for all ε>0, then P(Y≤ε)=1 for all ε>0, limit P(Y=0)=1. Contradicts continuous density (no atom). More simply for ε>0 P(Y>ε)=0 for all ε>0 means Y=0 a.s., not continuous density. Contradiction. Therefore t0=∞ and S(t)>0 for all t≥0.

Then for all s,t≥0, conditioning on Y>t positive, memoryless implies
S(s+t)=S(s)S(t).
Also S(0)=P(Y>0)=1. Since S positive continuous, define h(t)=log S(t) for t≥0. Then h(s+t)=h(s)+h(t). h is continuous, h(0)=0, nonincreasing. Standard continuous Cauchy equation on R_+ yields h(t)= -p t for some p∈R. Nonincreasing and S≤1 gives -p≤0, so p≥0. If p=0, S(t)=1 for all t, hence Y=0 a.s., contradicting existence of a density (or integrability support). Thus p>0. Therefore
S(t)=e^{-pt}, t≥0.
Thus CDF F(t)=1-S(t)=1-e^{-pt}, density f(t)=p e^{-pt} for t≥0, zero else. Hence Y~Exp(p). QED.

Need ensure S(0)=1: For Y∈R_+, P(Y>0)=1? If Y can be 0, P(Y>0) may not be 1. But with a density, P(Y=0)=0, so P(Y>0)=1. Good.

Potential issue continuous density on R_+ could have atom no. okay.

Need mention Cauchy on R+ proof? Since "rigorous reasoning" maybe state standard but can prove briefly: h(t)/t = h(1) for rationals? For reals via continuity. Or h(q)=q h(1) for rational q; for real t, use rationals q_n→t and continuity: h(t)=lim h(q_n)=lim q_n h(1)=t h(1). Since domain nonnegative and additivity. Let p=-h(1). h(t)= -pt. Good.

Need final answer in Markdown. Could include parameter convention. Good.