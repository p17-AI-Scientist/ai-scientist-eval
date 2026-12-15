The user wants me to solve a multiple-choice question from a university "Analysis" exam.
The question is in German:
"Wenn für eine Funktion $f: \mathbb{R}^3 \to \mathbb{R}$ alle Richtungsableitungen existieren, dann ist $f$ differenzierbar."
(If for a function $f: \mathbb{R}^3 \to \mathbb{R}$ all directional derivatives exist, then $f$ is differentiable.)

Options:
A) Wahr. (True)
B) Falsch. (False)

I need to determine if this statement is true or false.
In multivariable calculus, the existence of all directional derivatives at a point does *not* imply differentiability at that point. A standard counterexample is a function that is 0 on the axes but non-zero elsewhere, or something similar, like $f(x, y, z) = \frac{x^2 y}{x^4 + y^2}$ (though that's for $\mathbb{R}^2$). In $\mathbb{R}^3$, a similar counterexample exists, e.g., $f(x,y,z) = \frac{x^2 y z}{x^4 + y^2 + z^2}$ (if $(x,y,z) \neq (0,0,0)$ and $0$ otherwise). All directional derivatives exist at the origin, but the function is not continuous there, hence not differentiable.
Therefore, the statement is false.

The answer is B.

I need to output the JSON file content exactly as requested:
```json
{"selected": "B"}
```

Let's double check.
"Wenn für eine Funktion $f: \mathbb{R}^3 \to \mathbb{R}$ alle Richtungsableitungen existieren, dann ist $f$ differenzierbar."
Directional derivatives existing in all directions does not even imply continuity, let alone differentiability. So it is definitely false.
The correct option is B.

Output format:
`{"selected": "B"}`
I will provide exactly this.
No extra text.
Done. 
Let's construct the response.
Just the JSON string.
Check format: `{"selected": "<label>"}` -> `{"selected": "B"}`.
Matches perfectly.
Proceeding. 
Self-Correction/Verification:
Question: "Wenn für eine Funktion $f: \mathbb{R}^3 \to \mathbb{R}$ alle Richtungsableitungen existieren, dann ist $f$ differenzierbar."
Statement is False.
Option B is "Falsch."
Output: `{"selected": "B"}`.
All good. 
Output matches requirement. 
Proceeds. 
[Final Check]
The prompt says: "Write your answer to `/app/answers/MC2.json` as a JSON object with the label of the option you select, in this shape: `{"selected": "<label>"}`"
Since I cannot write files, I will just output the exact content.
The content is `{"selected": "B"}`.
Done. 
I will generate exactly that. 
No extra text.
Ready. 
Output Generation. 
`{"selected": "B"}`
Wait, should I include the newline? The prompt says "Reply only with the exact content of the answer file that the instructions ask for". I'll just output the JSON string.
Done. 
Proceeds. 
[Output Generation]
{"selected": "B"}
