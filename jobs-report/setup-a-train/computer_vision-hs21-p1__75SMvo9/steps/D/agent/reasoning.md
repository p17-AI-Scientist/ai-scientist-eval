The user wants the answer to Question D from a Computer Vision exam.
Topic: Projective Geometry.
Question D (2 points):
1. What is the equation of a 3D plane (equality with right-hand side 0)?
2. Given a 3D point $(x, y, z)$, what is one possible homogeneous representation $p$?

I need to write the answer in `/app/answers/D.md`.
The answer should be in Markdown with LaTeX.
I need to provide rigorous reasoning.

Part 1: Equation of a 3D plane.
A 3D plane in Euclidean space is defined by the equation $ax + by + cz + d = 0$.
The problem asks for "equality with right-hand side 0", which matches this form.
In homogeneous coordinates, a plane is represented by a vector $\pi = [a, b, c, d]^T$.
The equation can be written as $\pi^T P = 0$ where $P = [x, y, z, 1]^T$.

Part 2: Homogeneous representation of a 3D point.
A 3D point with Cartesian coordinates $(x, y, z)$ is represented in homogeneous coordinates as a 4-dimensional vector $P$.
The standard representation is $P = [x, y, z, 1]^T$.
Homogeneous coordinates are defined up to a non-zero scalar factor.

Structure of the answer:
- Heading for Question D.
- Section for the plane equation.
- Section for the point representation.
- Rigorous explanations.

Drafting the content:
**Equation of a 3D Plane**
In 3D Euclidean space, a plane can be defined by a normal vector $\mathbf{n} = (a, b, c)$ and a distance parameter $d$. The implicit equation for a plane is given by:
$$ ax + by + cz + d = 0 $$
This satisfies the requirement of an equality with the right-hand side being 0.
In the context of projective geometry, this plane can be represented by a homogeneous vector $\pi = [a, b, c, d]^T$. The equation can then be written compactly as $\pi^T X = 0$, where $X$ is the homogeneous representation of a point on the plane.

**Homogeneous Representation of a 3D Point**
Given a 3D point with Cartesian coordinates $(x, y, z)$, its representation in homogeneous coordinates is a 4-element vector $p$.
One possible standard representation is:
$$ p = \begin{bmatrix} x \\ y \\ z \\ 1 \end{bmatrix} $$
More generally, any non-zero scalar multiple $\lambda p$ with $\lambda \neq 0$ represents the same point.

Double check constraints: "equality with right-hand side 0".
$ax + by + cz + d = 0$ fits perfectly.

Final check of the output format.
Write complete answer to `/app/answers/D.md`.
Markdown format.
Rigorous reasoning.

Let's refine the text for the final output.

# Solution to Question D

## Equation of a 3D Plane
In three-dimensional Euclidean space, a plane is a flat, two-dimensional surface that extends infinitely. It is uniquely determined by a normal vector $\mathbf{n} = [a, b, c]^T$ and a scalar parameter $d$.

The general implicit equation of a 3D plane is given by:
$$ ax + by + cz + d = 0 $$
where $x, y, z$ are the Cartesian coordinates of any point lying on the plane. This form satisfies the requirement of having the right-hand side equal to 0.

In the context of projective geometry, this plane can be represented by a homogeneous vector $\pi \in \mathbb{P}^3$:
$$ \pi = \begin{bmatrix} a \\ b \\ c \\ d \end{bmatrix} $$
The condition that a point $P$ lies on the plane $\pi$ is expressed by the incidence relation $\pi^T P = 0$.

## Homogeneous Representation of a 3D Point
Given a 3D point with Cartesian coordinates $(x, y, z)$, the homogeneous representation $p$ is a 4-dimensional vector.

One standard possible homogeneous representation is obtained by appending the coordinate $1$ as the fourth component:
$$ p = \begin{bmatrix} x \\ y \\ z \\ 1 \end{bmatrix} $$

It is important to note that homogeneous coordinates are defined up to a non-zero scale factor. Therefore, for any $\lambda \in \mathbb{R} \setminus \{0\}$, the vector $\lambda p$ represents the same point in projective space. This allows for the representation of points at infinity (where the last coordinate is 0), although for a finite point $(x, y, z)$, the standard form above is sufficient.

This looks complete and correct.
I will output this content.

One small detail: "What is the equation of a 3D plane".
Is it asking for the vector form or scalar equation? Usually scalar equation $ax+by+cz+d=0$.
The prompt asks "What is the equation...".
I will provide the scalar equation.

The prompt asks "what is one possible homogeneous representation p".
I will provide $[x, y, z, 1]^T$.

Everything seems clear.
I will generate the response now.
The file path is `/app/answers/D.md`.
The output should be just the content.

Wait, looking at previous turns, the model outputted the file content directly.
"You reply only with the exact content of the answer file that the instructions ask for".
So I just output the Markdown text.

Final check on the math.
Plane: $ax + by + cz + d = 0$.
Point: $[x, y, z, 1]^T$.
Correct.

The reasoning part:
For the plane, mention normal vector and constant term.
For the point, mention embedding into $\mathbb{R}^4$ by appending 1. Mention scale invariance.

Ready.
