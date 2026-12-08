```markdown
Sei
\[
f(x,y)=e^{\sin x+y^2}.
\]
Die partiellen Ableitungen ergeben sich mit der Kettenregel:
\[
\frac{\partial f}{\partial x}(x,y)
= e^{\sin x+y^2}\cos x,
\]
und
\[
\frac{\partial f}{\partial y}(x,y)
= e^{\sin x+y^2}\cdot 2y
=2y\,e^{\sin x+y^2}.
\]
Da \(f\) stetig partiell differenzierbar ist, ist die Jacobimatrix für alle \((x,y)\in\mathbb R^2\) gegeben durch
\[
\boxed{
J_f(x,y)
=
\begin{pmatrix}
e^{\sin x+y^2}\cos x & 2y\,e^{\sin x+y^2}
\end{pmatrix}.
}
\]
```
