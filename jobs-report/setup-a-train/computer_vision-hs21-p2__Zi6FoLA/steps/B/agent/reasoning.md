We need answer B only? User provided question B after previous A. Need produce exact content of answer file /app/answers/B.md. We must not include A? They ask taking exam, topic Deep Learning, Question B. Previous assistant answered A but now question B. We need answer B. Need two well-known nonlinear activation functions, definitions, rough shape between -10 and 10. We can choose ReLU and sigmoid or tanh. Need rigorous reasoning. Text only, describe shape or table/ASCII. Markdown. Need exact content of B.md. We must only reply with answer file content. No extraneous.

Need include definitions, plots. Let's craft.

Need name two: ReLU and sigmoid. Definitions:

ReLU(x)=max(0,x)= {0 if x<=0, x if x>0}. Nonlinear because not affine. For x in [-10,10]: for negative half identically 0; at 0 0; positive linear slope 1. Rough shape: horizontal at y=0 for x<0 then diagonal line y=x for x>=0, kink at origin. ASCII maybe.

Sigmoid σ(x)=1/(1+e^{-x}). Maps R to (0,1), monotonic increasing, S-shaped. At x=0, 0.5; as x→-∞ 0; x→∞ 1. On -10 to 10, near 0 for x<= -5, near 1 for x >=5, smooth transition. Could include table values at -10,-5,-2,0,2,5,10: sigmoid values approx 0.000045, 0.0067, 0.119, 0.5, 0.881, 0.9933, 0.99995. ReLU values -10 ->0, -5->0, -2->0,0->0,2->2,5->5,10->10. ASCII art combined? Maybe simple.

Need "rigorous reasoning for each claim". State them as common activation functions, nonlinear. Plot rough. We can describe.

Need consider if "plot rough shape between -10 and 10" for both. Use ASCII art. Need ensure ASCII readable.

Possible answer:

# Answer B

Two well-known non-linear activation functions are ReLU and sigmoid.

1. Rectified Linear Unit (ReLU):
Definition: ReLU(x)=max(0,x)=...
Nonlinearity: For x<0 output constant 0; for x>0 output identity. It is piecewise linear; not representable as a single affine function because e.g. ReLU(-1)=0 and ReLU(1)=1 but affine would imply ... Actually rigorous: ReLU(0)=0, ReLU(1)=1, ReLU(-1)=0; if affine ax+b, from ReLU(0)=0 b=0; ReLU(1)=1 a=1; then at -1 would be -1, not 0. So nonlinear.
Shape: zero for all x<0, then straight line y=x for x>=0, kink at origin. Over [-10,10], left half lies on x-axis, right half rises from 0 to 10.
ASCII:
 y
10 |         /
   |        /
 5 |      /
   |    /
 0 |----+------------ x
   -10      0       10
Maybe x-axis label.

2. Sigmoid:
σ(x)=1/(1+e^{-x}), also logistic activation.
Properties: strictly increasing, differentiable, range (0,1), σ(0)=1/2, limits. Nonlinear: σ(0)=1/2, σ(1)=1/(1+e^{-1})≈0.731, σ(-1)≈0.269; if affine through these? Actually any three points not collinear proves nonlinear. Simpler: not linear because σ(x)+σ(-x)=1 not 2σ(0)? Wait σ(x)+σ(-x)=1 for all x, so if affine, f(x)+f(-x)=2b, constant, equals 1, b=0.5. Need slope? Could use σ(1)-σ(-1) != 2(σ(2)? Hmm. Or note derivative varies. Could state obvious from formula e^{-x}; not affine.

Shape: S-shaped curve, flat near y=0 for large negative x, increases smoothly, passes through (0,0.5), saturates near y=1 for large positive x. Over [-10,10], essentially 0 for x<-5, rises around 0, essentially 1 for x>5.

ASCII:
 y
1 |            ______
  |         /
0.5|-------/
  |     /
0 |____/
   -10  0  10

Could include table.

Need maybe use tanh alternative? Sigmoid and ReLU enough.

Need final only content. Since "Your reply is saved verbatim as that file". Only answer content. Include markdown.

Need not mention "Question B". But okay.

Let's produce concise yet rigorous.

Need be careful ASCII alignment. Could include table of values instead of plot plus ASCII. The note says describe shape in words, or table/ASCII. We can include both description and ASCII. Keep within.

Potential final:

# Answer B

Two standard nonlinear activation functions are the Rectified Linear Unit (ReLU) and the sigmoid (logistic) function.

## 1. ReLU
Definition:
\[
\operatorname{ReLU}(x)=\max(0,x)=
\begin{cases}
0, & x\le 0,\\
x, & x>0.
\end{cases}
\]
Nonlinearity justification: If it were affine, \(\operatorname{ReLU}(x)=ax+b\). From ReLU(0)=0 get b=0; from ReLU(1)=1 get a=1; but at x=-1 affine would give -1 whereas ReLU(-1)=0. Contradiction. Hence nonlinear.

Shape on [-10,10]: For all negative x it is exactly 0, so the graph lies on the horizontal axis from -10 to 0. At x=0 it is 0. For positive x it is y=x, so it rises linearly from 0 to 10. The graph has a kink at the origin and is zero on the left half.

ASCII:
```
 y
10 |               /
   |              /
 5 |            /
   |          /
 0 |----------+---------------- x
  -10        0        10
```
(For x<0, y=0; for x>0, y=x.)

Need maybe line from origin slope. Could look okay.

## 2. Sigmoid
Definition:
\[
\sigma(x)=\frac{1}{1+e^{-x}}.
\]
Properties: range (0,1), σ(0)=1/2, strictly increasing, limits. Nonlinearity: derivative σ'(x)=σ(x)(1-σ(x)), which is not constant (e.g. σ'(0)=1/4 while σ'(1)≈0.1966), so not affine.

Shape: S-shaped. It is approximately 0 for x much less than 0, passes through (0,0.5), saturates toward 1. Over [-10,10]: near 0 on left, rise around 0, near 1 on right.

ASCII:
```
 y
1 |                  ______
  |               /
0.5|-----------/
  |        /
0 |_____/
  -10    0     10
```
Table:
x: -10 -5 -2 0 2 5 10
σ: 0.000045 0.0067 0.119 0.5 0.881 0.9933 0.99995

Need maybe "plot rough shape between -10 and 10" satisfied. Could add ReLU table too? ASCII enough.

Need final only this. 
Wait, there's a subtlety: The current question is B, but conversation includes A answer. The system says reply only exact content of answer file that instructions ask for. It likely expects B.md content, not A. We should not include "Answer A". Good.

Let's final with Markdown.