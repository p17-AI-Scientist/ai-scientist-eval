The user wants me to answer a multiple-choice question from a university-level "Analysis" exam.
Question: If for a function $f: \mathbb{R}^3 \to \mathbb{R}$ all directional derivatives exist, then $f$ is differentiable.
Options:
A) True.
B) False.

Mathematical fact: The existence of all directional derivatives at a point does not imply differentiability. For example, the function $f(x, y) = \frac{xy^2}{x^2+y^4}$ for $(x,y) \neq (0,0)$ and $f(0,0)=0$ has all directional derivatives at $(0,0)$ but is not continuous, hence not differentiable. Even if all partial derivatives exist, it doesn't guarantee differentiability (though here it says *all* directional derivatives). Wait, even stronger, existence of all directional derivatives is a weaker condition than differentiability. Differentiability requires the linear approximation to hold uniformly.
So the statement is False.

Therefore, the correct option is B.

Format required:
```json
{"selected": "B"}
```
Wait, checking the prompt: `{"selected": "<label>"}`. Yes.
I will output just the JSON as requested.
Double check: Is there any case where existence of all directional derivatives implies differentiability? No. Even if they are continuous, it's not enough; you need the partial derivatives to be continuous (C^1) or the function to satisfy the definition of differentiability.
So B is definitely correct.
I will produce the exact JSON.
