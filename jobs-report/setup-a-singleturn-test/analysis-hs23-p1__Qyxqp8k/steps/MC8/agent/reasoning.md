The user wants me to solve Question MC8 from the provided exam problem.
Question MC8 asks for the value of the double integral:
$$ I = \int_0^1 \int_{y^4}^1 y^3 e^{x^2} \, dx \, dy $$

Let's look at the region of integration $D$:
$0 \le y \le 1$
$y^4 \le x \le 1$

We need to swap the order of integration because $\int e^{x^2} dx$ has no elementary antiderivative.
Let's sketch the region $D$:
$x$ goes from $y^4$ to $1$. So $y^4 \le x \le 1$.
Since $y \ge 0$, we have $y \le x^{1/4}$.
Also $y \ge 0$.
And $x$ goes up to 1.
So the region is bounded by $y=0$, $x=1$, and $x=y^4$ (which means $y=x^{1/4}$).
In terms of $x$ first, $x$ ranges from 0 to 1.
For a fixed $x$, $y$ ranges from 0 to $x^{1/4}$.

Let's verify this.
Original: $y \in [0, 1]$, $x \in [y^4, 1]$.
If $y=0$, $x \in [0, 1]$.
If $y=1$, $x \in [1, 1]$.
The curve is $x = y^4 \implies y = x^{1/4}$.
So for a given $x \in [0, 1]$, $y$ goes from 0 to $x^{1/4}$.
Thus, the integral becomes:
$$ I = \int_0^1 \int_0^{x^{1/4}} y^3 e^{x^2} \, dy \, dx $$

Now evaluate the inner integral with respect to $y$:
$$ \int_0^{x^{1/4}} y^3 e^{x^2} \, dy = e^{x^2} \left[ \frac{y^4}{4} \right]_{y=0}^{y=x^{1/4}} $$
$$ = e^{x^2} \left( \frac{(x^{1/4})^4}{4} - 0 \right) = e^{x^2} \frac{x}{4} $$

Now evaluate the outer integral with respect to $x$:
$$ I = \int_0^1 \frac{x}{4} e^{x^2} \, dx $$
Let $u = x^2$, then $du = 2x \, dx \implies x \, dx = \frac{1}{2} du$.
When $x=0$, $u=0$. When $x=1$, $u=1$.
$$ I = \frac{1}{4} \int_0^1 e^u \frac{1}{2} \, du = \frac{1}{8} \int_0^1 e^u \, du $$
$$ = \frac{1}{8} [e^u]_0^1 = \frac{1}{8} (e^1 - e^0) = \frac{e-1}{8} $$

Let's check the options:
A) $e/8$
B) $(e-1)/4$
C) $(e-1)/8$
D) $e/4$

The calculated value is $(e-1)/8$, which corresponds to option C.

Let's double check the integration limits and the swap.
Original: $y$ from 0 to 1. For each $y$, $x$ from $y^4$ to 1.
This describes the region under $x=y^4$ in the first quadrant, bounded by $x=1$.
Wait, $x \ge y^4$ means to the right of the curve $x=y^4$.
And $x \le 1$ means to the left of $x=1$.
So for a fixed $x$, $y^4 \le x \implies y \le x^{1/4}$.
Since $y \ge 0$, $y$ goes from 0 to $x^{1/4}$.
$x$ goes from 0 to 1.
Yes, the limits are correct.

Inner integral: $\int_0^{x^{1/4}} y^3 e^{x^2} dy = e^{x^2} \frac{x}{4}$. Correct.
Outer integral: $\int_0^1 \frac{x}{4} e^{x^2} dx$.
Substitution $v = x^2$, $dv = 2x dx \implies x dx = dv/2$.
Integral becomes $\frac{1}{4} \int_0^1 e^v \frac{dv}{2} = \frac{1}{8} (e-1)$. Correct.

So the answer is C.
The requested format is:
```json
{"selected": ["C"]}
```
Check if there are any other interpretations. "exactly the set of correct options". Only one is correct.
Everything seems solid.
I will produce the JSON.
No extra text.
Done. 
Let's quickly review the other questions just in case, but I only need to answer MC8.
MC8: C.
Output matches requirement.
Proceed. 
Final check of the question text:
"Welchen Wert hat \int_0^1 \int_{y^4}^1 y^3 e^{x^2} \, dx \, dy?"
Options: A) e/8, B) (e-1)/4, C) (e-1)/8, D) e/4.
My result: (e-1)/8. Matches C.
Format: `{"selected": ["C"]}`.
Ready. 
Output matches exactly. 
Proceeding. 
(Self-Correction/Verification during thought)
Could the region be interpreted differently?
$\int_0^1 dy \int_{y^4}^1 dx \dots$
$0 \le y \le 1$, $y^4 \le x \le 1$.
Yes, this is standard.
The swap is correct.
Integration is correct.
Result is correct.
Option C is correct.
All good. 
Output generation. 
```json
{"selected": ["C"]}
```
Done. 
I will produce exactly that. 
No extra words. 
Proceeds. 
[Final Check]
Question: MC8
Value: (e-1)/8
Option: C
JSON: {"selected": ["C"]}
Matches instruction. 
Done. 
Output Generation. 
(Note: I'll make sure to follow the exact format requested: `{"selected": ["C"]}`)
The prompt says: `Write your answer to `/app/answers/MC8.json` as a JSON object that lists the labels of the options you select, in this shape: \n\n```json\n{"selected": ["<label>"]}\n```\n\nOnly this file is graded.`
Since I can't write files, I will just output the JSON string as requested, or just the JSON content. The prompt says "Your reply is saved verbatim as that file." So I will output just the JSON.
Actually, it says "Reply only with the exact content of the answer file that the instructions ask for, in the format they ask for (e.g. Markdown or JSON)."
So I will output exactly:
```json
{"selected": ["C"]}
```
Wait, should I include the markdown code fences? The prompt says "in this shape: ```json ... ```". Usually, it's safer to just output the JSON itself or with the fences. I'll stick to just the JSON to be safe, or include the fences as shown. I'll output exactly the JSON object.
Let's just output `{"selected": ["C"]}`.
Done. 
Proceeds. 
[Final Output Generation] -> `{"selected": ["C"]}`
Everything is consistent.
Done. 
(Self-Correction/Refinement during generation prep)
I will provide exactly `{"selected": ["C"]}`.
No extra text.
Ready. 
Output matches. 
Proceeds. 
[Done] 
`{"selected": ["C"]}`
