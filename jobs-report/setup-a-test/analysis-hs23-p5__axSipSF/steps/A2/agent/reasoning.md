We need answer A2. Need consider all real solutions from A1. Need determine alpha for which exists bounded nontrivial solution on (0,∞). Need rigorous. Need be careful alpha values and behavior as x→0+ and x→∞. Equation y' + x^alpha y=0. General solutions.

We need classify α such that there is C≠0 with y bounded on (0,∞). Bounded means there exists M s.t. |y(x)|≤M for all x>0. Nontrivial C≠0.

From A1:
α≠-1: y=C exp(- x^{α+1}/(α+1)).
α=-1: y=C/x.

Need check bounded on entire positive half-line including near 0 and infinity.

Let β = α+1. For α≠-1, exponent E(x)= - x^{α+1}/(α+1) = - x^β/β. Need y=C e^{E(x)}. Bounded iff E(x) is bounded above (since can go -∞ okay, but +∞ not), because e^E bounded iff E bounded above on interval. Nonzero C irrelevant.

Analyze x>0.

- If β>0 (α>-1): x^β as x→0+ →0; as x→∞ →∞. E = - x^β/β.
  Sign depends on β? β>0. As x→∞, x^β/β →∞, E→ -∞. As x→0, E→0. But need bounded above: E ≤? For x>0, x^β≥0, β>0 so E≤0. Bounded above by 0. Also e^E≤1. Bounded. So all α>-1 yield bounded nontrivial (e.g. C=1). Wait check α=0: y=e^{-x} bounded yes. α=1: y=e^{-x^2/2}. yes. α=-0.5 (β=0.5): y=e^{-2 sqrt x}, as x→0 e^0=1; as ∞→0. bounded. yes.

- If β<0 (α<-1): Let γ=-β= -α-1 >0. Then E = - x^β/β = - x^{-γ}/(-γ)= x^{-γ}/γ >0. As x→0+, x^{-γ}→∞, E→∞, so e^E→∞. Not bounded. As x→∞, E→0. So unbounded near 0. Thus no nontrivial bounded. For C? If C=0 trivial. Nontrivial unbounded. So none α<-1.

- α=-1: y=C/x. On (0,∞). As x→0+, |C|/x→∞ for C≠0. Not bounded. Could there be trivial? only zero. Nontrivial no. So α=-1 no.

Thus answer α>-1. Need perhaps α? Check α=-1? no. α>-1.

Need write A2.md with reasoning. Should mention use A1. Need exact content. Since user asks "Reply only with exact content of answer file..." So final should be Markdown. Use German maybe. Need include rigorous.

Need maybe subtle: If α>-1 bounded by |C| since exponent ≤0. For α≤? For α<-1 exponent tends +∞ as x→0 so no. For α=-1 no.

Let's craft concise. Need maybe answer "genau für α>-1". Include equation. Need no extra.

Final.