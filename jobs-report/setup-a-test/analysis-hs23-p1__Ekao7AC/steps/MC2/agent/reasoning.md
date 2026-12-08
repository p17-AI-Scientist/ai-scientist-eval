The user wants me to answer a multiple-choice question from a university-level "Analysis" exam.
Question MC2 asks: "If for a function $f: \mathbb{R}^3 \to \mathbb{R}$ all directional derivatives exist, then $f$ is differentiable."
Options: A) True, B) False.

In multivariable calculus, the existence of all directional derivatives does not imply differentiability. Differentiability requires that the function is well-approximated by a linear map (the derivative) in a neighborhood, which is a stronger condition than just having directional derivatives along all lines. A classic counterexample is $f(x,y) = \frac{x^2 y}{x^4 + y^2}$ (or similar functions that are 0 on axes but not continuous). Wait, for directional derivatives to exist everywhere, the function usually needs to be continuous along rays from the origin, but not necessarily continuous overall or differentiable.
A standard counterexample is $f(x,y) = \frac{x^3 y}{x^6 + y^2}$ or $f(x,y) = \frac{xy^2}{x^2+y^4}$. Actually, a simpler one is $f(x,y) = 1$ if $y=x^2$ and $x \neq 0$, and $0$ otherwise. Along any line through the origin, $f$ is eventually 0, so all directional derivatives at $(0,0)$ exist and are 0. But $f$ is not continuous at $(0,0)$, hence not differentiable.
Therefore, the statement is False.

So the correct option is B.

Format required:
```json
{"selected": "<label>"}
```
So:
```json
{"selected": "B"}
```
I will output exactly this.
Check formatting instructions: "Write your answer to `/app/answers/MC2.json` as a JSON object with the label of the option you select, in this shape: `{"selected": "<label>"}`"
I will just provide the JSON content as requested.
Wait, the prompt says "Your reply is saved verbatim as that file." So I just output the JSON.
Let's double check the statement: "Wenn für eine Funktion $f: \mathbb{R}^3 \to \mathbb{R}$ alle Richtungsableitungen existieren, dann ist $f$ differenzierbar." -> False. B is correct.
Output matches requirement.
Done. 
I will produce exactly the JSON.
No extra text.
Proceed. 
Self-Correction/Verification during thought: 
Is there any case where existence of all directional derivatives implies differentiability? No, not even continuity. The statement is definitely false.
Option B corresponds to "Falsch".
Format: `{"selected": "B"}`
Ready. 
Output matches. 
Proceeds. 
[Output Generation] -> `{"selected": "B"}`
All good. 
Note: The prompt says "You answer exam questions. You cannot run tools, execute code, or write files. Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for (e.g. Markdown or JSON). Your reply is saved verbatim as that file."
So I will just output the JSON string.
Done. 
Output: `{"selected": "B"}`
Wait, should I include markdown code blocks? The prompt says "in this shape: ```json ... ```" but also says "Reply only with the exact content of the answer file". Usually, just the raw JSON is safer, or I can include the markdown block if it's standard. I'll just output the raw JSON to be safe, or follow the exact shape. I will output just the JSON object.
Actually, the prompt example shows:
```json
{"selected": "<label>"}
```
I will output exactly `{"selected": "B"}`.
Done. 
Proceeds. 
[Final Check]
Question: MC2
Statement: Existence of all directional derivatives => differentiable.
Fact: False.
Option: B.
JSON: `{"selected": "B"}`
Matches. 
Output matches requirement. 
Done. 
(Self-Correction/Refinement during thought)
I will strictly output `{"selected": "B"}`. No markdown formatting to be strictly compliant with "exact content of the answer file".
Ready. 
Output Generation. 
`{"selected": "B"}`
Done. 
[Output] -> `{"selected": "B"}`
(Note: I'll just paste the JSON directly)
All steps verified. 
Proceeds. 
[Final Output Generation]
{"selected": "B"}
