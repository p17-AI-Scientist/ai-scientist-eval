We need answer A2 only? User provided question A2 and asks write complete answer to /app/answers/A2.md. Need produce content for A2. We can refer to A1 results. Need determine alpha real for which exists bounded non-trivial solution y:(0,∞)->R of y'+x^α y=0. Non-trivial means not identically zero. Need analyze behavior as x→0+ and x→∞.

From A1:
α≠-1: y_C(x)=C exp(- x^{α+1}/(α+1)).
α=-1: y_C=C/x.

Need existence of C≠0 such that y_C bounded on (0,∞). Bounded includes near 0 and infinity. Since C nonzero, analyze f.

Case α=-1: |C|/x → ∞ as x→0+; unbounded. No.

Case α≠-1: Let β=α+1. y=C exp(- x^β/β) (since α+1=β). β≠0. Need exp(- x^β/β) bounded on (0,∞).

For x→0+: x^β→0 if β>0; →∞ if β<0.
For x→∞: x^β→∞ if β>0; →0 if β<0.

Consider β>0 (α>-1): as x→0+, exponent →0, y→C finite. As x→∞, x^β→∞, exponent -∞/β? Actually -x^β/β → -∞, so y→0. Bounded. Any C, nonzero exists. So all α>-1.

Consider β<0 (α<-1): write β=-γ, γ>0. y=C exp(- x^{-γ}/(-γ)) = C exp( x^{-γ}/γ). As x→0+ exponent → +∞, so y→ ±∞ for C≠0. Unbounded. No.

Thus α>-1. Check at α=-1 excluded unbounded. So α>-1.

Need rigorous reasoning. Could also direct from solutions. Need answer file Markdown. Since only A2.

Need ensure "beschränkte nicht-triviale Lösung" maybe function bounded on domain. At α>-1 yes. At α=-1 no. At α<-1 no.

We should produce answer. Maybe mention if C=0 trivial; need C≠0. Since C arbitrary nonzero. For α>-1, choose C=1 e.g. bounded. Need prove bounded: exp(-x^{α+1}/(α+1)) lies between? Since x^{α+1}≥0, denominator positive, exponent ≤0, so 0< y≤1 for C=1. Thus bounded. For α<-1, α+1<0. Let γ=-(α+1)>0. Then y=C exp(x^γ/γ? Wait α+1=-γ, denominator α+1=-γ, - x^{α+1}/(α+1)= - x^{-γ}/(-γ)= x^{-γ}/γ = 1/(γ x^γ). Yes →∞ as x→0+. Unbounded.

For α=-1: y=C/x →∞. Unbounded.

Need final only content exactly. Use Markdown.