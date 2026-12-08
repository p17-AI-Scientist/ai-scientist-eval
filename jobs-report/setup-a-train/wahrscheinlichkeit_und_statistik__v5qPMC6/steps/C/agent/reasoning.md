The user wants me to solve Question C of a university exam on Probability and Statistics.
The question asks to show that for a random variable $Y$ with values in $\mathbb{R}_+$ and a continuous probability density function, the exponential distribution $Exp(p)$ is equivalent to the memoryless property: $P[Y > s] = P[Y > s + t \mid Y > t]$ for all $s, t \in \mathbb{R}_+$.

Let's break it down:
1. Forward direction ($\implies$): If $Y \sim Exp(p)$, then show $P[Y > s] = P[Y > s + t \mid Y > t]$.
2. Reverse direction ($\Longleftarrow$): If $P[Y > s] = P[Y > s + t \mid Y > t]$ for all $s, t \in \mathbb{R}_+$, then $Y \sim Exp(p)$.

Forward direction:
Let $Y \sim Exp(\lambda)$ where $\lambda > 0$. The survival function is $S(t) = P(Y > t) = e^{-\lambda t}$.
Then $P(Y > s + t \mid Y > t) = \frac{P(Y > s + t \cap Y > t)}{P(Y > t)} = \frac{P(Y > s + t)}{P(Y > t)} = \frac{e^{-\lambda(s+t)}}{e^{-\lambda t}} = e^{-\lambda s} = P(Y > s)$.
This holds for all $s, t \ge 0$.

Reverse direction:
Assume $P(Y > s) = P(Y > s + t \mid Y > t)$ for all $s, t \ge 0$.
This implies $P(Y > s + t \mid Y > t) = \frac{P(Y > s + t)}{P(Y > t)} = P(Y > s)$.
So $P(Y > s + t) = P(Y > s) P(Y > t)$.
Let $S(t) = P(Y > t)$. Then $S(s+t) = S(s)S(t)$ for all $s, t \ge 0$.
Since $Y$ has a continuous probability density function, $S(t)$ is continuous.
Also $S(0) = P(Y > 0) = 1$. $S(t)$ is non-increasing and bounded between 0 and 1.
The only continuous solutions to Cauchy's functional equation $f(s+t) = f(s)f(t)$ are $f(t) = e^{ct}$ for some constant $c$.
Since $S(t)$ is non-increasing, $c$ must be negative. Let $c = -\lambda$ with $\lambda > 0$.
Thus $S(t) = e^{-\lambda t}$ for $t \ge 0$.
This is exactly the survival function of an exponential distribution with rate $\lambda$.
Thus $Y \sim Exp(\lambda)$.

Wait, the problem statement says $Y \sim Exp(p)$. Usually $p$ or $\lambda$ denotes the rate parameter. I will use $\lambda$ or $p$ as the parameter. The problem uses $p$, so I'll stick to $p$ or note that $p > 0$.
Let's structure the proof clearly.

Structure:
- Definition of conditional probability.
- Derive the functional equation $S(s+t) = S(s)S(t)$.
- Use continuity of the density to argue continuity of $S(t)$.
- Solve the functional equation to get $S(t) = e^{-pt}$.
- Conclude $Y \sim Exp(p)$.
- Also show the forward implication.
- Combine both directions for the equivalence.

Let's write it out carefully in German, as the exam is in German.

Proof steps:
$\implies$ Richtigkeit:
Sei $Y \sim Exp(p)$. Dann ist $P(Y > t) = e^{-pt}$ für $t \ge 0$.
Für $s, t \ge 0$ gilt:
$P(Y > s+t \mid Y > t) = \frac{P(Y > s+t, Y > t)}{P(Y > t)} = \frac{P(Y > s+t)}{P(Y > t)} = \frac{e^{-p(s+t)}}{e^{-pt}} = e^{-ps} = P(Y > s)$.
Damit ist die Bedingung erfüllt.

$\Longleftarrow$ Umkehrung:
Es gelte $P(Y > s) = P(Y > s+t \mid Y > t)$ für alle $s, t \ge 0$.
Mit der Definition der bedingten Wahrscheinlichkeit folgt:
$P(Y > s+t \mid Y > t) = \frac{P(Y > s+t \cap Y > t)}{P(Y > t)} = \frac{P(Y > s+t)}{P(Y > t)}$.
Die Annahme impliziert also $\frac{P(Y > s+t)}{P(Y > t)} = P(Y > s)$, bzw.
$P(Y > s+t) = P(Y > s) P(Y > t)$.
Definiere $S(t) := P(Y > t)$ als Überlebensfunktion. Dann erfüllt $S$ die Funktionalgleichung $S(s+t) = S(s)S(t)$ für alle $s, t \ge 0$.
Da $Y$ eine stetige Dichte besitzt, ist $S(t)$ stetig. Zudem gilt $S(0) = P(Y > 0) = 1$.
Die einzigen stetigen Lösungen der Cauchy-Funktionalgleichung $f(s+t) = f(s)f(t)$ mit $f(0)=1$ sind von der Form $f(t) = e^{ct}$ für eine Konstante $c \in \mathbb{R}$.
Da $S(t)$ eine Wahrscheinlichkeit ist und monoton fallend, muss $c < 0$ gelten. Setze $c = -p$ mit $p > 0$.
Somit gilt $S(t) = e^{-pt}$ für alle $t \ge 0$.
Das ist genau die Verteilungsfunktion der Exponentialverteilung mit Parameter $p$, d.h. $Y \sim Exp(p)$.

Zusammenfassung:
Die Äquivalenz ist gezeigt.

I will write this out in proper Markdown with LaTeX.
Check for any minor details: "Y mit Werten in $\mathbb{R}_+$" means support is $[0, \infty)$. "stetige Wahrscheinlichkeitsdichte" implies $S(t)$ is continuous.
The parameter is denoted by $p$ in the prompt. I'll use $p > 0$.
The reasoning is standard and rigorous.
I will formulate the answer exactly as requested.
Format: `/app/answers/C.md` content.
Language: German.
LaTeX math: inline and display math.
Structure:
- Einleitung
- $\implies$ Richtung
- $\Longleftarrow$ Richtung
- Schlussfolgerung
All good.
Let's draft it. 
Self-Correction/Verification during thought:
Is there any nuance about $p$? Sometimes $Exp(p)$ uses pdf $p e^{-px}$. That's standard.
The functional equation $S(s+t)=S(s)S(t)$ with continuity implies $S(t)=e^{ct}$. Since $S(t)$ is a survival function, $0 \le S(t) \le 1$, so $c \le 0$. Since $Y \sim Exp(p)$, $p>0$, so $c=-p$.
Everything is solid.
I will produce the final answer. 
Output matches the requested format.
Proceed. 
Output Generation. 
(Note: I'll make sure the formatting matches the prompt's request for Markdown/LaTeX and rigorous reasoning.)
Text:
Wir zeigen die Äquivalenz in beiden Richtungen. Sei $S(t) = P(Y > t)$ die Überlebensfunktion von $Y$.

($\implies$) Richtigkeit:
Sei $Y \sim Exp(p)$ mit $p > 0$. Dann gilt für alle $t \ge 0$:
$$P(Y > t) = \int_t^\infty p e^{-px} \, dx = e^{-pt}.$$
Für beliebige $s, t \ge 0$ berechnen wir die bedingte Wahrscheinlichkeit unter Verwendung der Definition $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ (für $P(B) > 0$):
$$P(Y > s + t \mid Y > t) = \frac{P(\{Y > s + t\} \cap \{Y > t\})}{P(Y > t)} = \frac{P(Y > s + t)}{P(Y > t)}.$$
Einsetzen der Exponentialverteilung ergibt:
$$\frac{e^{-p(s+t)}}{e^{-pt}} = e^{-ps - pt + pt} = e^{-ps} = P(Y > s).$$
Die Aussage ist also für die Exponentialverteilung erfüllt.

($\Longleftarrow$) Umkehrung:
Es gelte $P(Y > s) = P(Y > s + t \mid Y > t)$ für alle $s, t \ge 0$.
Unter der Annahme $P(Y > t) > 0$ folgt aus der Definition der bedingten Wahrscheinlichkeit:
$$P(Y > s + t \mid Y > t) = \frac{P(Y > s + t)}{P(Y > t)}.$$
Die gegebene Bedingung impliziert somit:
$$\frac{P(Y > s + t)}{P(Y > t)} = P(Y > s) \iff P(Y > s + t) = P(Y > s) P(Y > t).$$
Definieren wir $S(t) := P(Y > t)$, so erfüllt $S$ die Funktionalgleichung
$$S(s + t) = S(s) S(t), \quad \forall s, t \ge 0.$$
Da $Y$ eine stetige Dichte besitzt, ist die Verteilungsfunktion und damit auch $S(t)$ stetig. Zudem gilt $S(0) = P(Y > 0) = 1$.
Die einzigen stetigen Lösungen der Cauchy-Funktionalgleichung $f(s+t) = f(s)f(t)$ mit $f(0)=1$ sind Exponentialfunktionen der Form $f(t) = e^{ct}$ für eine Konstante $c \in \mathbb{R}$.
Da $S(t)$ eine Wahrscheinlichkeit repräsentiert und monoton nicht-wachsend ist, muss $c < 0$ gelten (ansonsten würde $S(t)$ gegen Unendlich streben oder konstant 1 bleiben, was einer Degeneration widerspricht). Setzen wir $c = -p$ mit $p > 0$, so erhalten wir:
$$S(t) = e^{-pt}, \quad t \ge 0.$$
Dies ist genau die Überlebensfunktion der Exponentialverteilung mit Parameter $p$. Folglich gilt $Y \sim Exp(p)$.

(Zusammenfassung)
Beide Implikationen sind gezeigt, somit gilt die Äquivalenz:
$$Y \sim Exp(p) \iff P[Y > s] = P[Y > s + t \mid Y > t], \quad s, t \in \mathbb{R}_+.$$
Q.E.D.

This looks complete and rigorous. I will output it exactly.
One minor point: $P(Y>t)>0$ is guaranteed for $t<\infty$ if $p>0$, which we establish in the reverse direction. It's fine.
The prompt asks for `/app/answers/C.md`. I will just provide the content.
Ready. 
Output matches response. 
Proceeds. 
[Self-Correction/Refinement during thought]
Check if the prompt uses $\mathbb{R}_+$ or $[0, \infty)$. It uses $\mathbb{R}_+$. I'll stick to that.
The proof is standard. I'll format it nicely.
All good. 
Output Generation. 
(Note: I will ensure the LaTeX compiles correctly in standard markdown viewers.)
Done. 
Output matches the final text. 
Proceeds. 
[Final Check of the Prompt]
"Zeige, dass für eine Zufallsvariable $Y$ mit Werten in $\mathbb{R}_+$ und mit einer stetigen Wahrscheinlichkeitsdichte gilt
$Y \sim Exp(p) \iff P[Y > s] = P[Y > s + t | Y > t], \quad s, t \in \mathbb{R}_+$"
Everything matches.
I will produce the answer. 
[Output Generation] -> *Proceeds*
