The user wants me to answer a question about Bayesian linear regression.
Question: In Bayesian linear regression, we use a single deterministic weight vector $w$ when making a prediction $y^*$ for a test point $x^*$.
Options: A) True, B) False.

In Bayesian linear regression, instead of using a single deterministic weight vector, we integrate over the posterior distribution of the weights $p(w|X, Y)$.
The predictive distribution is $p(y^*|x^*, X, Y) = \int p(y^*|x^*, w) p(w|X, Y) dw$.
So we do NOT use a single deterministic weight vector. We marginalize over the weights.
Therefore, the statement is False.

Option B is False.

Let's double check.
Bayesian linear regression contrasts with standard linear regression (which finds a point estimate $w$ via MLE or MAP). In Bayesian linear regression, we maintain a distribution over $w$ and predict by averaging over this distribution.
So the statement "we use a single deterministic weight vector $w$ when making a prediction" is definitely False.

Answer format:
```json
{"selected": "B"}
```

I will output exactly this JSON.
Done. 
Check format: `{"selected": "<label>"}`
Label is "B".
Ready. 
Output matches requirement. 
Proceed. 
No extra text.
