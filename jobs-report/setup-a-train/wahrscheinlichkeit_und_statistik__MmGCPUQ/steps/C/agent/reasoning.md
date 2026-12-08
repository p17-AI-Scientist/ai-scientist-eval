We need answer C only? User now question C. Need produce exact content for /app/answers/C.md. Need rigorous proof. Need parse statement: Y values in R_+ with continuous density. Show Y ~ Exp(p) iff P[Y>s] = P[Y>s+t | Y>t], s,t in R_+. Wait notation Exp(p) perhaps rate p? In A λ=-log(0.95). But C uses Exp(p). Need be careful: Exponential with parameter p? German often Exp(λ) with density λe^{-λx}, rate. Statement: P[Y>s] = P[Y>s+t | Y>t]. This equality for all s,t≥0. This is memoryless property. But note if all? For Y exponential, yes. Conversely, for continuous density, memoryless implies exponential. Need prove rigorously. Need address p>0. Need show survival function satisfies S(s+t)=S(s)S(t)? Let's derive.

Given P[Y>s] = P[Y>s+t | Y>t] = P[Y>s+t]/P[Y>t] (provided P[Y>t]>0). Since Y in R_+ continuous density, survival S(u)>0? Need prove for all u? If density continuous and positive? Wait exponential equivalence requires support? The claim as stated may be false if survival hits zero or if density not positive? Let's examine. If S(u)>0 for all u ≥0? For a random variable with values in R+ and continuous density, survival could be zero after finite support (e.g. uniform on [0,1]) and memoryless equation may fail for t within support? Let's test equation P[Y>s] = P[Y>s+t | Y>t]. For uniform(0,1). Take t=0.5,s=0.4: LHS=0.6. RHS=P[Y>0.9|Y>0.5]=0.1/0.5=0.2 fail. Maybe could hold for a degenerate at 0? Continuous density no. But there may be distributions with survival positive until a finite endpoint, memoryless equation? It leads S(s+t)=S(s)S(t) for all s,t where S(t)>0. If S(t)=0 then condition P[Y>s+t|Y>t] undefined if P[Y>t]=0. Usually conditional requires positive prob. The equation maybe for all s,t. Need handle.

Need show if memoryless then S(s+t)=S(s)S(t) for all s,t? We need divide by S(t). If S(t)>0. If S(t)=0, RHS undefined; maybe assume t such that P[Y>t]>0. Could derive. For continuous distribution with S(0)=1 and S eventually maybe 0. Memoryless equation for all t with S(t)>0 implies S(s+t)=S(s)S(t). For s=0 trivial. A nonnegative nonincreasing right-continuous survival function satisfying multiplicative Cauchy. Need show S(u)=e^{-pu} as long as positive, then cannot hit zero? Let's see. If S(t0)=0, then for any u<t0? Could be. But equation with t fixed where S(t)>0. For all s. If S(t)>0, S(s+t)=S(s)S(t). If S(t0)=0, then for t<t0 positive. As s→t0-t, S(s+t)=S(t0)=0, RHS S(s)S(t)>0 if S(s)>0, contradiction. Thus no finite t0 with S(t0)=0 if all smaller positive. Since S(0)=1 and right continuity, positive on [0,∞). Thus S>0 all. Then derive exponential. Need use continuous density maybe to get survival differentiable. We can use continuity density to show S is differentiable, then differentiate. Or use Cauchy via log on rationals. Need rigorous.

Also potential issue "Y ∼ Exp(p)" with p maybe parameter λ. Need state p>0. If p=0? no.

Need provide both directions. Let's craft.

Let S(y)=P(Y>y). Since Y has continuous density f, S is continuously differentiable with S'(y)=-f(y) for y≥0 (for continuous f, derivative exists? S(y)=∫_y∞ f(u) du; fundamental theorem if f continuous gives S'=-f(y)). Actually for y>0; at 0 maybe if support. But enough.

Forward direction: Y~Exp(p) with density f(y)=p e^{-py} for y≥0. Then S(y)=e^{-py}. For s,t≥0, P(Y>s+t | Y>t)= S(s+t)/S(t)= e^{-p(s+t)}/e^{-pt}=e^{-ps}=S(s). Done.

Converse: Suppose memoryless equality for all s,t≥0 (with denominator >0; S(t)>0). Then for t≥0:
P(Y>s)= P(Y>s+t|Y>t)= S(s+t)/S(t). Thus S(s+t)=S(s)S(t). Need S(t)>0. Show S(t)>0 all t: Since S(0)=1. Suppose there is t0>0 with S(t0)=0. Let t0=inf{u:S(u)=0}? Because S right-continuous? S has continuous density, S continuous. If finite. Since S(0)=1, by continuity there is interval positive before t0 and S(t0)=0. Choose t<t0 with S(t)>0. Then for s=t0-t, S(s+t)=S(t0)=0, but S(s)S(t) >0? Need S(s)>0. Since s=t0-t <t0, and t0 is inf where S=0, S(s)>0. Contradiction. More carefully define t0 = inf{u≥0: S(u)=0}, if finite; for any u<t0, S(u)>0 by definition (if S nonincreasing and continuous). Then t=t0/2? Let t<t0, s=t0-t, both <t0, so S(s)>0 and S(t)>0. S(s+t)=S(t0)=0, contradiction S(s)S(t)>0. Thus no finite t0, S(t)>0 for all t. Good.

Then S(s+t)=S(s)S(t) for all s,t≥0. S is continuous and positive. Define g(t)=log S(t). Then g(s+t)=g(s)+g(t), g(0)=0. g continuous because S continuous positive. Cauchy's exponential: g(t)=ct for some c∈R. Since S(t)≤1 nonincreasing, c≤0. Also S not constant 1? If c=0, S=1, then Y=∞ impossible? Wait Y values real, survival 1 for all t means P(Y>t)=1 all t, not proper distribution. With density, S(t)→0 as t→∞? For a finite real-valued random variable with density, yes Y finite a.s., so S(t)→0. Thus c<0. Let p=-c>0. Then S(t)=e^{-pt}; hence CDF F(t)=1-e^{-pt}, density p e^{-pt}, so Y∼Exp(p). Need maybe show S(t)→0 because Y has density/proper. Since Y∈R_+, P(Y<∞)=1. For density f with integral 1, ∫_t∞ f→0 as t→∞, so S(t)→0. This gives c<0. Or if c=0, S=1 and total mass? impossible since ∫f=1? Actually if S=1 for all t, then F(t)=0 for all t, density f=0 a.e., contradiction. Good.

Alternative differentiation: From S(s+t)=S(s)S(t), set s=t? Differentiate with respect to s at s=0: S'(t)=S'(0)S(t), S'(0)=-p, solve. Need justify. But continuous differentiability. That's simpler. Let's use derivative method maybe.

Let's formulate:

By assumption equality and positivity:
S(s+t)=S(s)S(t). Since f continuous, S∈C^1 and S'=-f. Differentiate w.r.t. s at s=0:
S'(t) = S'(0)S(t). Let S'(0) = -f(0). Wait S'(0) = -f(0) if f continuous at 0 and integration from 0∞. Since density for y≥0, f(0) finite? Continuous on [0∞)? yes. Let p=f(0). Since S(t)>0 and S nonincreasing, p≥0. If p=0 then S'(t)=0 all t, S=1, contradiction. So p>0. Solve ODE: S'(t)=-p S(t), S(0)=1 => S(t)=e^{-pt}. Then density p e^{-pt}.

Need check S'(0) equals? S(t)=∫_t∞ f(u)du; S'(t)=-f(t) for t≥0 if f continuous. So p=f(0). But exponential rate p equals density at zero. Fine. If f continuous only on R_+ including 0. If not at endpoint? Could use derivative at t>0 and limit. Or use g method avoiding derivative at 0. Actually g method maybe robust. But can use S differentiable and derivative at s=0 with right derivative. Since equality for s≥0 and differentiate w.r.t. s from right at 0. S'(0+) = -f(0). Good.

Need maybe mention if equality is for conditional P[Y>s+t | Y>t], we require P[Y>t]>0. We showed positivity. But initial assumption may include t with P=0? Conditional undefined; convention restrict to S(t)>0. We can state after showing S(t)>0 all t from memoryless, no issue. Need avoid circular: To show S(t)>0 all t, used equation for t with S(t)>0. If S(t0)=0 finite, choose t<t0 positive. Then equation at t positive and s=t0-t gives contradiction. So okay.

Let's also consider statement notation: They write \(Y \sim Exp(p)\) and \(P[Y>s]=P[Y>s+t|Y>t]\). I should match. Need answer in Markdown. Since this is C.md only. Need maybe include "Antwort zu Aufgabe C". Not too verbose but rigorous. Desired oververbosity 5. Provide proof.

Need think about possible subtlety: The iff statement as written uses P[Y>s] = P[Y>s+t | Y>t] for s,t. For exponential, yes. For converse, need continuous density. We show. Need mention p>0. Let's craft final with boxed conclusion.

Need not include A/B. The final answer should be exact content of C.md. We can use LaTeX. Let's write:

Sei \(S(u)=P[Y>u]\). Da \(Y\) eine stetige Dichte \(f\) besitzt, ist \(S(u)=\int_u^\infty f(x)\,dx\) stetig und (für \(u\ge0\)) differenzierbar mit \(S'(u)=-f(u)\); insbesondere \(S(0)=1\).

Hinrichtung:
If Y∼Exp(p), p>0, density f(x)=p e^{-px} for x≥0 and 0 otherwise. Then S(u)=e^{-pu}. For s,t≥0, S(t)>0, so
P[Y>s+t|Y>t]=S(s+t)/S(t)=...=e^{-ps}=S(s)=P[Y>s].

Rückrichtung:
Assume property. First show S(t)>0 for all t≥0. Suppose finite t0 with S(t0)=0. Set t0=inf{u:S(u)=0}; then for any u<t0 S(u)>0. Choose t<t0 and s=t0-t. Both t,s<t0, so S(t),S(s)>0. The property (valid since S(t)>0) gives S(s+t)=S(s)S(t), i.e. 0=S(t0)=S(s)S(t)>0 contradiction. Therefore S>0.

Then for all s,t≥0:
S(s+t)=S(s)S(t).
Because S is differentiable, differentiate w.r.t. s at s=0:
S'(t) = S'(0)S(t) \quad? Wait differentiating S(s+t)=S(s)S(t) with respect to s at s=0: left derivative at s=0 is S'(t) (since derivative of S(s+t) wrt s at 0 is S'(t)); right derivative is S'(0)S(t). Yes. Let p=-S'(0). Since S nonincreasing, S'(0)≤0. p≥0. Need show p>0. If p=0 then S'(t)=0 for all t, S constant 1, contradiction to ∫ f=1 / S(t)→0. So p>0. Then ODE S'(t)=-pS(t), S(0)=1. Solve S(t)=e^{-pt}. Therefore F(t)=1-e^{-pt}, density f(t)=p e^{-pt}, so Y∼Exp(p). Wait if p=-S'(0), equation S'(t)=-p S(t). Yes.

Need justify S nonincreasing: yes survival. If p=0, S'(t)=0, S constant 1. But since Y has density with total integral 1, S(t)→0 as t→∞? Actually if S=1 for all finite t, then P(Y>t)=1 all t, so P(Y=∞)?? But Y has values in R, cannot be ∞, so P(lim?) Since ∩_{n}{Y>n} = {Y=∞}, probability 0, but S(n)=1 for all n, continuity from above with decreasing events P(∩)=lim P=1, contradiction to Y finite a.s. For density integral, S(t)→0. We can simply say because \(Y\) has a probability density on R_+, \(S(t)=\int_t^\infty f(x) dx \to0\) as t→∞. Thus not constant 1, p>0. Actually if p=0 ODE S'=0 -> S=1 for all t, contradicting limit 0. Good.

But wait: Differentiate w.r.t. s at s=0 requires equality for s=0? It holds for all s. S is differentiable at 0 from right. If f continuous at 0. Good. If f continuous only for x>0? "stetige Wahrscheinlichkeitsdichte" on R+ maybe continuous on [0∞)? If not at 0, we can differentiate at s=t? Alternative derive for t>0 and let? Let's be robust: We can use differentiability for t>0 and set s? From S(s+t)=S(s)S(t). For fixed s>0, differentiate w.r.t. t at t=0 requires t=0 endpoint. But we need S'(0). Could instead for u>0 differentiate w.r.t s? Choose s variable and t fixed: S'(s+t)=S'(s)S(t). Let s→0? Since S'(x)=-f(x), continuous, S'(s)→ -f(0). Hmm same. Or define for t>0: set s→? To get ODE, fix t and differentiate at s? S'(s+t)=S'(s)S(t). Let s→0: S'(t)=S'(0+)S(t) if derivative right at 0 exists. Continuous density at 0. If not, we can define p = -lim_{s→0+} S'(s). But okay.

Alternative avoid derivative at 0: For any t>0, S'(t) =? Differentiate S(s+t)=S(s)S(t) with respect to t at t? Let's fix s>0: S'(s+t)=S(s)S'(t). Let s→? Could set s small? Hmm.

Could use log and Cauchy: Since S positive and continuous, define g(t)=ln S(t); then g(s+t)=g(s)+g(t). This avoids derivative at 0 and only uses continuity. Then standard theorem. But need show g continuous. It is. Then g(t)=ct for some c. This is elegant and less derivative issues. But we may need prove Cauchy theorem? We can state with one line: continuous Cauchy equation. Since exam, accepting known result. Since desired rigorous, maybe derive on rationals then extend by continuity. Could be. Let's decide.

The derivative method is fine. Need note S'(0) exists. Since density continuous, S is C^1 on [0∞) if f continuous on [0∞). If endpoint issue minimal. Use derivative method concise. Could also include Cauchy alternative maybe not needed.

Need also mention if Y∼Exp(p) with p positive; if p is rate. If textbook uses parameter maybe density p e^{-p x}. Good.

Need consider statement "stetige Wahrscheinlichkeitsdichte" could mean continuous density, but not necessarily at 0. We can say "für \(t>0\)" derivative; to get p use right derivative at 0. Most exam solutions use derivative.

Let's produce final. Include title "Aufgabe C". Make sure final is only file content. Should be Markdown. Use display math.

Let's draft final:

```
Sei \(S(u)=...\).

### Hinrichtung
...
### Rückrichtung
...
```

Need maybe mention conditional probability denominator. Let's write elegantly.

Potential issue in converse: The property as given \(P[Y>s]=P[Y>s+t|Y>t]\). Multiply by \(P[Y>t]\): \(S(s)S(t)=S(s+t)\). This assumes \(S(t)>0\). We first show positivity. But to show positivity we used property for t as chosen. We can structure:

Assume property for all s,t for which conditional probability is defined. Since S(0)=1. Suppose S(t0)=0. Let \(\tau=\inf\{u:S(u)=0\}\). If τ finite. For t<τ, S(t)>0. Pick t<τ and s=τ-t (positive). Then S(t)>0, so property at t gives \(S(t)S(s)=S(t+s)=S(τ)=0\). But \(s<τ\)? If t<τ, s=τ-t. Is s<τ? Yes if t>0. If t=τ? no. Choose t=τ/2, s=τ/2 perhaps. Need t,s < τ. If t=τ/2, s=τ/2 both < τ if τ>0. Then S both >0. Contradiction. Good. Use τ/2.

Then positivity. Then S(s+t)=S(s)S(t). Good.

Now ODE. Differentiate. Let \(p=-S'(0)\). Need p>0. Since \(S\) is nonincreasing and not constant. Why not constant? If S≡1, then \(P[Y>u]=1\) for all u, which is impossible for a real-valued random variable with density (or since S(u)→0). So p>0. Then solve.

Actually if S≡1, density f=0 a.e. but total integral 0 not 1. Since \(S'(u)=-f(u)\), S'=0 a.e. But anyway.

Solve: \(S'(t)=-pS(t)\). General solution \(S(t)=Ce^{-pt}\), S(0)=1 => C=1. Therefore S(t)=e^{-pt}. Then F(t)=1-S(t). The corresponding density is \(p e^{-pt}\) for t≥0. Thus Y∼Exp(p). Done.

Need maybe include at end: "Damit ist die Äquivalenz gezeigt."

Let's final.