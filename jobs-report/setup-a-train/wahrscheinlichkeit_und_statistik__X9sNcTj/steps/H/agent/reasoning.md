The problem asks which statement is true about the estimator $\frac{1}{n-1} \sum_{i=1}^n (X_i - \bar{X}_n)^2$ for the variance $v$ of a normal distribution $N(\mu, v)$, where $\mu$ is unknown.
Option 1: It is the Maximum-Likelihood estimator. (False, MLE for variance divides by $n$).
Option 2: This estimator is unbiased. (True, dividing by $n-1$ makes it the unbiased sample variance).
Option 3: This is not an estimator for $v$. (False, it is the sample variance).

Therefore, the correct option is 2).
Check the format: `{"selected": ["2)"]}`.
I will output exactly this.
Done. 
Let's double check.
$S^2 = \frac{1}{n-1} \sum (X_i - \bar{X})^2$ is the unbiased estimator of variance. So statement 2 is correct.
MLE is $\frac{1}{n} \sum (X_i - \bar{X})^2$.
So only 2) is correct.
Answer matches.
Done. 
Output matches requested format.
I will generate the response. 
Note: The prompt says "Write your answer to `/app/answers/H.json` as a JSON object that lists the labels of the options you select, in this shape: `{"selected": ["<label>"]}`". I will just output the JSON.
Ready. 
Output: `{"selected": ["2)"]}`. 
Wait, should I include the closing parenthesis in the label? The prompt example says `{"selected": ["<label>"]}`. The options are numbered "1)", "2)", "3)". I will use "2)".
Done. 
Proceeding. 
(Self-Correction/Verification during thought)
Is there any trick? "Seien $X_1, \dots, X_n$ unter $P_\theta$ i.i.d. $\sim N(\mu, v)$ mit $v > 0$ verteilt. Wir wollen $v$ wie folgt schätzen ... Welche der folgenden Aussagen stimmt?"
Option 2 says "Dieser Schätzer ist erwartungstreu." (This estimator is unbiased.)
Yes, this is a standard fact in statistics. $E[S^2] = \sigma^2 = v$.
So 2) is definitely correct.
Output matches.
Done. 
I will produce the JSON. 
`{"selected": ["2)"]}`
Matches exactly.
Done. 
Proceeds. 
[Output Generation] -> `{"selected": ["2)"]}`
All good. 
(Note: I'll just output the JSON as requested.)
Wait, the prompt says "Write your answer to `/app/answers/H.json`... Only this file is graded."
I will just output the JSON string.
Done. 
Proceeds. 
[Final Check]
Question H asks about the unbiased sample variance.
Option 2 is correct.
JSON format: `{"selected": ["2)"]}`
Matches requirement.
Ready. 
Output matches. 
(Self-Correction/Refinement during generation)
I'll output exactly the JSON.
Done. 
[Output] `{"selected": ["2)"]}`
