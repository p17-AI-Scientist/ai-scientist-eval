The user wants the answer to Question B of the exam.
Question B asks how to combine a hash function $H: \mathcal{X}' \rightarrow \mathcal{X}$ and a PRF $F: \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$ to build a MAC for messages in $\mathcal{X}'$.
It also asks what property of $H$ is required for the resulting MAC scheme to be strongly unforgeable.
No proof is required.

Construction:
Tag(K, M) = F(K, H(M)) for M in X'.
Verification: Verify(K, M, T) = (T == F(K, H(M))).

Property of H:
If $H$ is not collision resistant, an adversary might find $M_1 \neq M_2$ such that $H(M_1) = H(M_2)$.
Suppose the adversary gets a tag for $M_1$, i.e., $T = F(K, H(M_1))$.
Since $H(M_1) = H(M_2)$, $T$ is also a valid tag for $M_2$.
If the adversary asks for a tag for $M_1$, they can output $(M_2, T)$.
Since $M_2 \neq M_1$, this is a forgery for a new message.
So collision resistance of $H$ is required.
Wait, let's check if there are other properties. What if $H$ is not collision resistant?
Yes, collision resistance is the standard requirement for this construction (NMAC/MAC-Hash construction).
Is there any other property? Usually collision resistance is sufficient.
Let's double check.
If $H$ is collision resistant, then finding $M, M'$ such that $H(M) = H(M')$ is hard.
So an adversary cannot easily find a collision to reuse a tag.
Thus, collision resistance of $H$ is the required property.

Let's write down the construction and the property clearly.

Construction:
For a key $K \in \{0, 1\}^k$ and message $M \in \mathcal{X}'$, define the tag as:
$\text{Tag}(K, M) = F(K, H(M))$.

Required property of $H$:
$H$ must be collision-resistant.

Explanation (brief, as rigorous reasoning is requested):
If $H$ is not collision-resistant, an adversary can find two distinct messages $M, M' \in \mathcal{X}'$ such that $H(M) = H(M')$. By obtaining a valid tag for $M$, the adversary can simply output $(M', T)$ as a valid forgery for a new message $M'$. Thus, collision resistance prevents this type of forgery.

Let's format this properly for `/app/answers/B.md`.
I will use Markdown with LaTeX math.

```markdown
# Problem 1, Question B: MAC Construction using a Hash Function

## Construction
To build a MAC scheme for messages in $\mathcal{X}'$ using the hash function $H: \mathcal{X}' \rightarrow \mathcal{X}$ and the PRF $F: \{0, 1\}^k \times \mathcal{X} \rightarrow \mathcal{T}$, we define the Tag algorithm as follows:
For a key $K \in \{0, 1\}^k$ and a message $M \in \mathcal{X}'$, the tag is computed by:
$$ \text{Tag}(K, M) = F(K, H(M)) $$

## Required Property of $H$
The hash function $H$ must be **collision-resistant**.

## Reasoning
If $H$ is not collision-resistant, an adversary can efficiently find two distinct messages $M, M' \in \mathcal{X}'$ such that $H(M) = H(M')$. 
Suppose the adversary queries the MAC oracle for a tag on message $M$ and receives $T = F(K, H(M))$. 
Since $H(M) = H(M')$, the value $T$ is also a valid tag for the message $M'$ because $F(K, H(M')) = F(K, H(M)) = T$. 
The adversary can then output $(M', T)$ as a forgery. Since $M' \neq M$, this constitutes a successful forgery for a new message, breaking the strong unforgeability of the MAC scheme. Therefore, collision resistance of $H$ is necessary to prevent this collision-based forgery.
```

Check constraints: "Write your complete answer to `/app/answers/B.md` in Markdown... Give rigorous reasoning for each claim... Only this file is graded."
The response should just be the markdown content.
I will output the markdown content directly.
I should make sure the formatting matches what is expected. The prompt says "Reply only with the exact content of the answer file that the instructions ask for". So I will provide the markdown text.

Let's review the prompt again: "Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."

The text looks solid. Construction is standard. Property is collision resistance. Reasoning is standard collision argument.
Points: 2 points. So it's a short answer.
I will write it out clearly.
One minor detail: is there any other property? E.g. second-preimage resistance? Collision resistance implies second-preimage resistance (if you can find a second preimage for $M$, you can find a collision for $M$ and $M'$, though technically collision resistance is the standard and sufficient condition stated in textbooks like Katz-Lindell). So collision resistance is the correct answer.

Final check of the text:
Construction: Tag(K, M) = F(K, H(M))
Property: Collision resistance.
Reasoning: Finding M, M' with H(M)=H(M') allows tag reuse, breaking unforgeability.

Looks good.
I will generate the response now.
I'll wrap it in standard markdown code block? No, "Reply only with the exact content of the answer file". So just the raw markdown text.
Wait, "Your reply is saved verbatim as that file." So I should just output the text of the file.

```markdown
# Problem 1, Question B: MAC Construction with Hashing

## Construction
We can construct a MAC scheme for messages in $\mathcal{X}'$ by first hashing the message and then applying the PRF $F$. For a key $K \in \{0, 1\}^k$ and a message $M \in \mathcal{X}'$, the Tag algorithm is defined as:
$$ \text{Tag}(K, M) = F(K, H(M)) $$

## Required Property of $H$
The hash function $H$ must be **collision-resistant**.

## Reasoning
Strong unforgeability requires that an adversary cannot produce a valid tag for any new message $M^*$ (one not previously queried). If $H$ is not collision-resistant, an adversary can efficiently find two distinct messages $M, M' \in \mathcal{X}'$ such that $H(M) = H(M')$. 

Suppose the adversary queries the MAC oracle for a tag on message $M$ and receives $T = F(K, H(M))$. Because $H(M) = H(M')$, the same tag $T$ is mathematically valid for $M'$ as well, since $F(K, H(M')) = F(K, H(M)) = T$. The adversary can then output the pair $(M', T)$ as a forgery. Since $M' \neq M$, this is a valid forgery for a new message. Thus, to prevent this type of tag-reuse attack, $H$ must be collision-resistant.
```
This is perfect. It answers the question, gives the construction, states the property, and gives the reasoning as requested.
I will output exactly this.
No extra fluff.
Done.
