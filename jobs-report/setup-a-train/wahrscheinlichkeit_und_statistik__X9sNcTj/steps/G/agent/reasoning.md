The problem asks for the distribution of $X^2 + Y^2$ where $X, Y \sim N(0, 1)$ are independent.
We know that if $X \sim N(0, 1)$, then $X^2 \sim \chi^2_1$.
The sum of two independent $\chi^2_1$ variables is $\chi^2_2$.
A $\chi^2_k$ distribution is equivalent to a Gamma distribution $\text{Gamma}(k/2, 1/2)$.
So $\chi^2_2 \sim \text{Gamma}(1, 1/2)$, which is an Exponential distribution with rate $\lambda = 1/2$.
Let's check the options:
1) $N(2, 1)$ - No.
2) $Exp(\frac{1}{2})$ - Yes, rate parameter is $1/2$.
3) $Exp(2)$ - No.

Wait, sometimes "Exp(lambda)" means mean $1/\lambda$ (rate $\lambda$) or mean $\lambda$ (rate $1/\lambda$). Usually in German/European contexts, $Exp(\lambda)$ means density $\lambda e^{-\lambda x}$. So rate $1/2$ matches $\chi^2_2$.
Let's verify: $P(X^2+Y^2 > t) = e^{-t/2}$. So rate is $1/2$.
Thus option 2) is correct.

Let's double check.
$X^2+Y^2 \sim \text{Exp}(1/2)$.
Option 2) says $Exp(\frac{1}{2})$.
Matches perfectly.

I will output `{"selected": ["2)"]}`.
Done. 
Wait, is there any ambiguity about parameterization? Sometimes $Exp(\lambda)$ means mean $\lambda$. But standard is rate. Even if it meant mean, $\chi^2_2$ has mean 2. If it meant mean 2, it would be $Exp(2)$ in mean-parameterization. But standard is rate. I'll stick with 2). In many German unis, $Exp(\lambda)$ means $f(x) = \lambda e^{-\lambda x}$. So rate $1/2$ is correct.

I will write `{"selected": ["2)"]}`.
Check format: `{"selected": ["<label>"]}`.
Ready. 
Output matches requirement.
Proceed. 
Self-Correction/Verification during thought:
Is $\chi^2_2$ exactly $Exp(1/2)$?
PDF of $\chi^2_2$: $f(x) = \frac{1}{2} e^{-x/2}$ for $x>0$. This matches $Exp(\lambda=1/2)$.
So option 2 is definitely correct.
Done. 
Output matches exactly. 
Proceeds. 
`{"selected": ["2)"]}`
Done. 
Final answer generation. 
(Note: The prompt asks for the exact content of the answer file. I will output just the JSON.)
All good. 
Proceeds. 
`{"selected": ["2)"]}`
