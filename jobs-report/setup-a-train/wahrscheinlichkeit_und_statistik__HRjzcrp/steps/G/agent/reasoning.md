The question asks for the distribution of $X^2 + Y^2$ where $X, Y \sim N(0, 1)$ are independent.
We know that if $X \sim N(0, 1)$, then $X^2 \sim \chi^2_1$.
The sum of independent $\chi^2_k$ variables is $\chi^2_{k_1+k_2}$.
So $X^2 + Y^2 \sim \chi^2_2$.
A $\chi^2_k$ distribution is equivalent to a Gamma distribution $Gamma(k/2, 1/2)$.
For $k=2$, $\chi^2_2$ is equivalent to $Gamma(1, 1/2)$, which is an Exponential distribution with rate $\lambda = 1/2$.
Wait, let's check the parameterization of Exponential distribution.
Usually, $Exp(\lambda)$ has pdf $\lambda e^{-\lambda x}$.
The pdf of $\chi^2_2$ is $\frac{1}{2} e^{-x/2}$ for $x > 0$.
So this matches $Exp(1/2)$.
Option 2 says $Exp(\frac{1}{2})$ verteilt ist.
Let's double check. Sometimes $Exp(\beta)$ means mean $\beta$, but usually in German contexts, $Exp(\lambda)$ means rate $\lambda$.
$\chi^2_2$ has pdf $\frac{1}{2} e^{-x/2}$. If $\lambda = 1/2$, pdf is $\frac{1}{2} e^{-x/2}$. This matches.
So option 2 is correct.

Let's verify option 1: $N(2, 1)$ is normal, but $X^2+Y^2 \ge 0$, so not normal.
Option 3: $Exp(2)$ would have pdf $2 e^{-2x}$, which is not correct.

Therefore, option 2 is the correct answer.
I will output `{"selected": ["2"]}`.
Wait, let's check if the notation $Exp(\lambda)$ means rate or scale. In probability theory, $Exp(\lambda)$ almost always means rate $\lambda$. The pdf is $\lambda e^{-\lambda x}$. Here $\lambda = 1/2$. So $Exp(1/2)$ is correct.
I'm confident.
Output matches format.
Done. 
Let's quickly re-read: "Seien $X, Y \sim N(0, 1)$ verteilt und unabhängig. Welche der folgenden Funktionen ist ...?" No, that was F. G says "Welche der folgenden Aussagen gilt?" (implied).
Options:
1) $X^2 + Y^2$ ist $N(2, 1)$ verteilt.
2) $X^2 + Y^2$ ist $Exp(\frac{1}{2})$ verteilt.
3) $X^2 + Y^2$ ist $Exp(2)$ verteilt.
Correct is 2.
Output: `{"selected": ["2"]}`.
Done. 
One minor point: sometimes $\chi^2_2$ is parameterized as Gamma(2, 1/2) or Gamma(1, 2) depending on shape/rate or shape/scale. But Exponential is Gamma(1, rate). Rate is 1/2. So Exp(1/2) is correct.
All good. 
Proceeding. 
Output matches requested format.
```json
{"selected": ["2"]}
```
Done. 
Self-Correction/Verification during thought: 
Is there any chance $Exp(\lambda)$ means mean $\lambda$? If mean is 1/2, rate is 2. But standard is rate. In German universities, $Exp(\lambda)$ is rate. So 1/2 is correct.
Also, $X^2+Y^2$ is $\chi^2_2$, which has mean 2. If it were $Exp(1/2)$ with rate parameter, mean is $1/(1/2) = 2$. Matches.
So 2 is definitely correct.
Final answer matches. 
Outputting. 
[Done]
