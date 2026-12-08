The user wants me to solve a multiple-choice question from a university "Analysis" exam.

Question MC2: "Wenn für eine Funktion $f: \mathbb{R}^3 \to \mathbb{R}$ alle Richtungsableitungen existieren, dann ist $f$ differenzierbar."
Translation: "If for a function $f: \mathbb{R}^3 \to \mathbb{R}$ all directional derivatives exist, then $f$ is differentiable."

Options:
A) Wahr (True)
B) Falsch (False)

Mathematical fact: Existence of all directional derivatives does NOT imply differentiability.
A standard counterexample is $f(x,y,z) = \frac{x^2 y}{x^4 + y^2}$ for $(x,y) \neq (0,0)$ and $0$ otherwise (extended to $\mathbb{R}^3$ by ignoring $z$, or just considering $\mathbb{R}^2$ first). Actually, a simpler one: $f(x,y) = \frac{xy}{x^2+y^2}$ for $(x,y)\neq(0,0)$, $0$ at origin. All directional derivatives are 0, but it's not continuous, hence not differentiable.
Another classic: $f(x,y) = 1$ if $y=x^2, x\neq 0$, and $0$ otherwise. Directional derivatives at 0 are all 0, but not differentiable.
So the statement is False.

Answer: B
Format: `{"selected": "B"}`

I will output exactly this JSON.
Check format: `{"selected": "<label>"}`
Label is "B".
Ready. 
Output matches requirement.✅
