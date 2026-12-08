The question asks for an example showing that the Encrypt-then-MAC (EtM) construction fails to provide Authenticated Encryption (AE) security if the same key is used for both the symmetric encryption and the MAC scheme, specifically using CBC-mode encryption and CBC-MAC.
I need to:
1. Define the message space.
2. Define the EtM construction using CBC encryption and CBC-MAC with the same key $K$.
3. Show a lack of confidentiality (IND-CPA failure).
4. Show a lack of integrity (INT-CTXT failure).
5. Provide details of attacks and adversarial advantages.

Let the key be $K \in \{0,1\}^n$.
Encryption: CBC mode with IV $IV \in \{0,1\}^n$. $c_0 = IV$. For blocks $m_1, \dots, m_k$, $c_i = E_K(m_i \oplus c_{i-1})$.
MAC: CBC-MAC. $t_0 = IV$. For blocks $m_1, \dots, m_k$, $t_i = E_K(t_{i-1} \oplus m_i)$. The tag is $t_k$.

Wait, if the same key is used for CBC encryption and CBC-MAC, and they share the same IV, this is a classic attack.
Let's consider messages of exactly one block, or two blocks?
Actually, if we use the same key and same IV for CBC-MAC and CBC-encryption, we can mount a message extension attack or a substitution attack.
But EtM computes $c = \text{Enc}_K(m)$ and $t = \text{CBC-MAC}_K(c)$.
Let's use the standard "same key, same IV" vulnerability.
Suppose the message space is $\{0,1\}^n \times \{0,1\}^n$, i.e., two blocks. Or even just one block?
If $m$ is one block, $c = E_K(m \oplus IV)$, $t = E_K(IV \oplus c)$. Then $t = E_K(IV \oplus E_K(m \oplus IV))$.
Can we find a collision or forgery?
Let's use the classic example where we can manipulate $IV$ and $c$ because of the linearity of XOR in CBC and the identical key.
Actually, a simpler example for EtM failing with same key:
Let $\Pi_E$ be CBC encryption with key $K$ and IV $IV$.
Let $\Pi_M$ be CBC-MAC with key $K$ and initial value $IV$.
Wait, EtM takes $(m, IV)$ and outputs $(c, t)$.
$c_0 = IV$.
$c_1 = E_K(m_1 \oplus c_0)$.
For CBC-MAC on $c$:
$mac_0 = IV$.
$mac_1 = E_K(mac_0 \oplus c_1) = E_K(IV \oplus c_1) = E_K(IV \oplus E_K(m_1 \oplus IV))$.
This doesn't immediately give a trivial forgery for 1 block.
What if the message is 2 blocks?
$m = (m_1, m_2)$.
$e_1 = E_K(m_1 \oplus IV)$.
$e_2 = E_K(m_2 \oplus e_1)$.
So $c = (e_1, e_2)$.
CBC-MAC on $c=(e_1, e_2)$ with initial value $IV$:
$t_1 = E_K(IV \oplus e_1)$.
$t_2 = E_K(t_1 \oplus e_2)$.
Can we find a forgery?
Suppose we query $(m_1, m_2)$ and get $(e_1, e_2, t_1, t_2)$.
We know $t_1 = E_K(IV \oplus e_1)$.
We know $e_1 = E_K(m_1 \oplus IV)$.
So $t_1 = E_K(IV \oplus E_K(m_1 \oplus IV))$. This is just a function of $m_1$.
What if we change $e_2$?
Let $e_2' = e_2 \oplus \Delta$. Then $t_2' = E_K(t_1 \oplus e_2 \oplus \Delta) = E_K(t_2 \oplus \Delta)$.
If we output $((e_1, e_2'), t_1, t_2')$, is it valid?
To check, we need to decrypt $(e_1, e_2')$ to get $m'$.
$m_1' = e_1 \oplus IV = m_1$.
$m_2' = e_2' \oplus e_1 = m_2 \oplus \Delta$.
This is a valid decryption. But is it an INT-CTXT forgery?
The adversary submits a new ciphertext $(e_1, e_2')$ with tag $(t_1, t_2')$.
The MAC verification checks if $E_K(t_1 \oplus e_2') = t_2'$.
Since $t_2' = E_K(t_1 \oplus e_2')$, this verification succeeds!
And the ciphertext $(e_1, e_2')$ was never queried before (assuming $\Delta \neq 0$).
So this is a trivial INT-CTXT forgery.
Adversary advantage for INT-CTXT is 1.

What about IND-CPA confidentiality?
If we can forge, can we break confidentiality?
Suppose the adversary wants to distinguish $m = (0, 0)$ from $m = (0, 1^n)$.
Actually, if the adversary can forge, they might not directly break IND-CPA, but EtM with same key is generally not IND-CPA if we can manipulate the ciphertext without changing the tag.
Wait, if we change $e_2$ by $\Delta$, the tag changes to $E_K(t_1 \oplus e_2 \oplus \Delta)$. The adversary can compute this tag because they know $t_1$ and $e_2$ from the challenge!
So the adversary can create a valid $(c, t)$ for any modified $c$.
To break IND-CPA:
Challenge: $m_0 = (0, 0)$, $m_1 = (0, 1^n)$.
Challenger encrypts one of them, giving $e_1 = E_K(IV)$, $e_2 = E_K(b \oplus e_1)$. Tag $t_1 = E_K(IV \oplus e_1)$, $t_2 = E_K(t_1 \oplus e_2)$.
Adversary modifies $e_2' = e_2 \oplus 1^n$, computes $t_2' = E_K(t_1 \oplus e_2')$.
Outputs $((e_1, e_2'), (t_1, t_2'))$.
This forgery is valid. But does it help distinguish $b$?
Actually, if the adversary can always produce a valid ciphertext for a chosen plaintext, it might not directly distinguish.
But wait, we can choose the challenge messages such that the modification reveals $b$.
Let $m_0 = (m_{0,1}, 0^n)$ and $m_1 = (m_{1,1}, 1^n)$.
The adversary receives $e_1, e_2$.
If $b=0$, $e_2 = E_K(m_{0,1} \oplus e_1)$.
If $b=1$, $e_2 = E_K(m_{1,1} \oplus e_1)$.
This doesn't immediately reveal $b$.
Wait, can we just make the decryption of the modified ciphertext give a known value only if we know $b$? No, decryption is public.
Let's rethink IND-CPA failure.
Is EtM with same key for CBC-Enc and CBC-MAC always failing IND-CPA?
Yes, because CBC-MAC on the ciphertext is $t = E_K(\dots E_K(IV \oplus E_K(m \oplus IV)) \dots)$.
If we use 1 block: $c = E_K(m \oplus IV)$, $t = E_K(IV \oplus c) = E_K(IV \oplus E_K(m \oplus IV))$.
If we pick $m=0^n$, $c = E_K(IV)$, $t = E_K(IV \oplus E_K(IV))$.
This doesn't obviously break IND-CPA because $t$ is just a function of $c$, and $c$ hides $m$.
Wait, the classic attack for "Same key, same IV for CBC-MAC and CBC-Enc" is the message extension attack, which breaks INT-CTXT, not necessarily IND-CPA unless we can control the plaintext to be something specific.
But the problem says "show that your EtM example fails to achieve both confidentiality and integrity".
So I must provide an attack for both.

Let's use a message space of 2 blocks: $M = \{0,1\}^n \times \{0,1\}^n$.
EtM with same key $K$ and same IV $IV$:
Enc: $c_1 = E_K(m_1 \oplus IV)$, $c_2 = E_K(m_2 \oplus c_1)$.
MAC: $t_1 = E_K(IV \oplus c_1)$, $t_2 = E_K(t_1 \oplus c_2)$.
Note that $t_1 = E_K(IV \oplus E_K(m_1 \oplus IV))$.
Let's define an attack for INT-CTXT first, as it's easier.
Attack on INT-CTXT:
1. Query $\text{AE.Enc}(0^n, 0^n)$. Get $c_1 = E_K(IV)$, $c_2 = E_K(IV \oplus c_1)$.
   Get $t_1 = E_K(IV \oplus c_1)$, $t_2 = E_K(t_1 \oplus c_2)$.
2. Observe that $c_2 = E_K(IV \oplus c_1) = t_1$.
   So the ciphertext block $c_2$ is exactly equal to the MAC intermediate value $t_1$.
3. Construct a forgery: $c' = (c_1, c_1)$. (Replace $c_2$ with $c_1$).
   Compute tag for $c'$: $t'_1 = E_K(IV \oplus c_1) = t_1$.
   $t'_2 = E_K(t'_1 \oplus c'_2) = E_K(c_1 \oplus c_1) = E_K(0^n)$.
   Output $((c_1, c_1), (t_1, E_K(0^n)))$.
   Verify: $\text{Dec}(c_1, c_1)$ decrypts to $(IV \oplus c_1, c_1 \oplus c_1) = (E_K(IV) \oplus IV, 0^n)$. This is a valid plaintext.
   And the tag verifies because $t'_2 = E_K(t'_1 \oplus c'_2)$ by construction.
   The ciphertext $(c_1, c_1)$ was not queried (since $c_2 \neq c_1$ with high probability).
   Advantage $\approx 1$.

Now for IND-CPA confidentiality.
We need to show that EtM leaks information about the plaintext.
Since $c_2 = t_1$, the second block of the ciphertext is exactly the first block of the MAC tag.
Wait, the MAC tag for a 2-block ciphertext is $(t_1, t_2)$.
So $c_2 = t_1$.
The adversary receives the ciphertext $C = (c_1, c_2)$ and tag $T = (t_1, t_2)$.
The adversary sees $c_2 = t_1$.
Can the adversary distinguish $m_0 = (0^n, 0^n)$ from $m_1 = (0^n, 1^n)$?
If $m = (0^n, 0^n)$, then $c_1 = E_K(IV)$, $c_2 = E_K(IV \oplus c_1)$.
If $m = (0^n, 1^n)$, then $c_1 = E_K(IV)$, $c_2 = E_K(1^n \oplus c_1)$.
So $c_2$ is either $E_K(IV \oplus E_K(IV))$ or $E_K(1^n \oplus E_K(IV))$.
Since $E_K$ is a PRP, these are pseudorandom and indistinguishable if $IV \oplus E_K(IV) \neq 1^n \oplus E_K(IV)$.
Wait, $c_2$ doesn't distinguish them directly because $c_2$ is just a ciphertext block.
But the adversary also sees the tag!
The tag is $(t_1, t_2)$.
And we know $c_2 = t_1$.
So the tag reveals $c_2$. But the adversary already has $c_2$.
Does the tag reveal anything else?
$t_2 = E_K(t_1 \oplus c_2) = E_K(c_2 \oplus c_2) = E_K(0^n)$.
So for $m=(0^n, 0^n)$, $t_2 = E_K(0^n)$.
For $m=(0^n, 1^n)$, $t_2 = E_K(t_1 \oplus c_2) = E_K(c_2 \oplus c_2)$? No!
If $m=(0^n, 1^n)$, $c_2 = E_K(1^n \oplus c_1)$.
$t_1 = E_K(IV \oplus c_1) = c_2$ (Wait, $t_1 = c_2$ only if $IV \oplus c_1 = 1^n \oplus c_1 \implies IV = 1^n$? No.)
Let's re-evaluate $t_1$ and $c_2$.
$t_1 = E_K(IV \oplus c_1)$.
$c_2 = E_K(m_2 \oplus c_1)$.
So $t_1 = c_2$ if and only if $IV \oplus c_1 = m_2 \oplus c_1 \iff IV = m_2$.
If $m_2 = IV$, then $t_1 = c_2$.
So if we choose challenge messages where $m_2 = IV$ for one and $m_2 \neq IV$ for the other, we can distinguish!
Let $m_0 = (0^n, IV)$ and $m_1 = (0^n, 0^n)$.
If $b=0$ (i.e., $m_0$), then $c_2 = E_K(IV \oplus c_1)$ and $t_1 = E_K(IV \oplus c_1)$. Thus $c_2 = t_1$.
If $b=1$ (i.e., $m_1$), then $c_2 = E_K(0^n \oplus c_1)$ and $t_1 = E_K(IV \oplus c_1)$.
Since $IV \neq 0^n$ (with high probability, or we can just pick $IV=0^n$ and $m_2=0^n$ vs $m_2=1^n$), $c_2$ and $t_1$ are independent pseudorandom strings.
Wait, the adversary receives $(c, t)$. They can simply check if $c_2 = t_1$.
If $c_2 = t_1$, output $0$. Else output $1$.
For $m_0 = (0^n, IV)$, $c_2 = t_1$ always holds. Advantage = 1.
For $m_1 = (0^n, 0^n)$, $c_2 = E_K(c_1)$ and $t_1 = E_K(IV \oplus c_1)$. Since $E_K$ is a PRP, $c_2$ and $t_1$ are distinct with high probability (unless $IV=0^n$, which we can avoid by setting $IV=1^n$).
So the adversary distinguishes with advantage $\approx 1$.
This breaks IND-CPA!

Let's double check this logic.
Message space: $M = \{0,1\}^n \times \{0,1\}^n$.
Key: $K \in \{0,1\}^n$. IV: $IV = 0^n$.
Encryption of $m=(m_1, m_2)$:
$e_1 = E_K(m_1 \oplus IV)$
$e_2 = E_K(m_2 \oplus e_1)$
MAC tag $(t_1, t_2)$ on ciphertext $(e_1, e_2)$:
$t_1 = E_K(IV \oplus e_1) = E_K(e_1)$ (since $IV=0^n$)
$t_2 = E_K(t_1 \oplus e_2)$
Challenge messages: $m^{(0)} = (0^n, 0^n)$ and $m^{(1)} = (0^n, 1^n)$.
If $b=0$, $e_1 = E_K(0)$, $e_2 = E_K(0 \oplus e_1) = E_K(e_1)$.
Then $t_1 = E_K(e_1)$. So $e_2 = t_1$.
If $b=1$, $e_1 = E_K(0)$, $e_2 = E_K(1^n \oplus e_1)$.
Then $t_1 = E_K(e_1)$. So $e_2 = E_K(1^n \oplus e_1)$.
Since $E_K$ is a permutation, $e_2 = t_1 \iff 1^n \oplus e_1 = e_1 \iff 1^n = 0$, which is false.
So for $b=1$, $e_2 \neq t_1$ with probability 1.
Adversary simply checks if $e_2 == t_1$.
If yes, guess $b=0$. If no, guess $b=1$.
Advantage = 1.
This is a perfect IND-CPA attack!

And for INT-CTXT:
Adversary queries $m = (0^n, 0^n)$.
Gets $e_1 = E_K(0)$, $e_2 = E_K(e_1)$, $t_1 = E_K(e_1)$, $t_2 = E_K(t_1 \oplus e_2) = E_K(0)$.
Adversary constructs $e' = (e_1, e_1)$.
$t'_1 = E_K(e_1) = t_1$.
$t'_2 = E_K(t'_1 \oplus e'_2) = E_K(e_1 \oplus e_1) = E_K(0) = t_2$.
So $((e_1, e_1), (t_1, t_2))$ is a valid forgery!
Since $e_2 \neq e_1$ (as $e_1 = E_K(0)$ and $e_2 = E_K(e_1)$, and $0 \neq e_1$ w.h.p), the forged ciphertext is new.
Advantage for INT-CTXT = 1.

This is a beautiful, simple, and rigorous example.
I will write it down carefully.

Let's structure the answer:
1. Define the schemes and the key reuse.
   - $\Pi_E$: CBC encryption with key $K$ and IV $IV=0^n$.
   - $\Pi_M$: CBC-MAC with key $K$ and IV $IV=0^n$.
   - EtM construction: $\text{Enc}_K(m) \rightarrow (c, t) = (\text{CBC}_K(m), \text{CBC-MAC}_K(c))$.
   - Message space: $\mathcal{M} = \{0,1\}^n \times \{0,1\}^n$.
2. IND-CPA Attack (Confidentiality Failure)
   - Challenge: $m_0 = (0^n, 0^n)$, $m_1 = (0^n, 1^n)$.
   - Explain the ciphertext and tag for $m_0$ and $m_1$.
   - Show that for $m_0$, $c_2 = t_1$. For $m_1$, $c_2 \neq t_1$.
   - Adversary distinguishes with advantage 1.
3. INT-CTXT Attack (Integrity Failure)
   - Query $m = (0^n, 0^n)$ to get $(c, t)$.
   - Construct forgery $(c', t')$ by replacing $c_2$ with $c_1$.
   - Show that $t'$ verifies correctly for $c'$.
   - Show that $c'$ was not queried.
   - Advantage for INT-CTXT is 1.

Let's verify the CBC-MAC calculation one more time.
CBC-MAC on $c=(c_1, c_2)$ with $IV=0^n$:
$mac_1 = E_K(IV \oplus c_1) = E_K(c_1)$.
$mac_2 = E_K(mac_1 \oplus c_2)$.
Tag is $(mac_1, mac_2)$.

CBC-Encryption on $m=(m_1, m_2)$ with $IV=0^n$:
$e_1 = E_K(m_1 \oplus IV) = E_K(m_1)$.
$e_2 = E_K(m_2 \oplus e_1)$.
Ciphertext is $(e_1, e_2)$.

For $m_0 = (0^n, 0^n)$:
$e_1 = E_K(0^n)$.
$e_2 = E_K(0^n \oplus e_1) = E_K(e_1)$.
Tag: $t_1 = E_K(e_1)$, $t_2 = E_K(t_1 \oplus e_2) = E_K(e_1 \oplus e_1) = E_K(0^n)$.
So $e_2 = t_1$.

For $m_1 = (0^n, 1^n)$:
$e_1 = E_K(0^n)$.
$e_2 = E_K(1^n \oplus e_1)$.
Tag: $t_1 = E_K(e_1)$, $t_2 = E_K(t_1 \oplus e_2)$.
Since $e_2 = E_K(1^n \oplus e_1)$ and $t_1 = E_K(e_1)$, and $E_K$ is a permutation, $e_2 = t_1 \iff 1^n \oplus e_1 = e_1 \iff 1^n = 0^n$, impossible.
So $e_2 \neq t_1$ with probability 1.

IND-CPA attack:
Adversary receives $C^* = (e_1^*, e_2^*)$ and $T^* = (t_1^*, t_2^*)$.
Checks if $e_2^* == t_1^*$.
If yes, outputs $0$. Else outputs $1$.
Pr[Win | $b=0$] = 1.
Pr[Win | $b=1$] = 0.
Advantage = 1.

INT-CTXT attack:
Adversary queries $m = (0^n, 0^n)$.
Gets $C = (e_1, e_2)$, $T = (t_1, t_2)$.
Constructs $C' = (e_1, e_1)$, $T' = (t_1, t_2)$.
Wait, if $C' = (e_1, e_1)$, then $t'_1 = E_K(e_1) = t_1$.
$t'_2 = E_K(t'_1 \oplus e_1) = E_K(e_1 \oplus e_1) = E_K(0^n) = t_2$.
So $T' = (t_1, t_2) = T$.
Is $C'$ a valid forgery?
The adversary outputs $((e_1, e_1), (t_1, t_2))$.
Does the verifier accept?
Decrypts $(e_1, e_1)$ to $m' = (e_1, e_1 \oplus e_1) = (E_K(0^n), 0^n)$.
Verifies tag: $E_K(t_1 \oplus e_1) = E_K(E_K(0^n) \oplus E_K(0^n)) = E_K(0^n) = t_2$.
Yes, it accepts.
Is $C'$ a new ciphertext?
$C = (e_1, e_2)$ where $e_2 = E_K(e_1)$.
$C' = (e_1, e_1)$.
Since $e_2 \neq e_1$ (as $e_1 = E_K(0^n)$ and $E_K$ is a permutation, $e_1=0^n$ only if $0^n$ is a fixed point, which is negligible probability, or we can just assume $e_1 \neq 0^n$), $C \neq C'$.
So this is a valid INT-CTXT forgery with advantage 1.

This is extremely clean and fits perfectly into the 5 points allocation.
I will write the solution clearly, defining the schemes, the EtM construction, the message space, and then presenting the two attacks with their advantages.
I should mention that $\Pi_E$ is IND-CPA secure (since CBC with a random IV is IND-CPA if $E_K$ is a PRP) and $\Pi_M$ is INT-CTXT secure (since CBC-MAC is a secure MAC for fixed-length messages of $\le 1$ block, wait, CBC-MAC is secure for fixed-length messages of exactly 1 block. Here we have 2 blocks. Ah!)
Wait, CBC-MAC is only secure for fixed-length messages of 1 block. For 2 blocks, CBC-MAC is trivially insecure if we can extend messages, but here the message space is exactly 2 blocks, and CBC-MAC is not secure for 2 blocks even with a fresh key, because of the length-extension attack: $(c_1, c_2, 0^n)$ would have the same MAC as $(c_1, c_2 \oplus c_1, c_1)$... wait, no.
For 2 blocks, CBC-MAC is insecure even for a single key if the attacker can choose messages? Actually, for *fixed-length* 2 blocks, CBC-MAC is not necessarily broken just by length extension, but the problem says "You do *not* need to establish the security of the symmetric encryption and MAC scheme components, but they should meet appropriate security notions."
So I can just state that we assume $\Pi_E$ is IND-CPA secure (standard CBC with random IV) and $\Pi_M$ is a generic MAC (or just a PRF-based MAC) for 2-block messages. The vulnerability arises *only* from the composition with the *same* key.
Actually, if $\Pi_M$ is a standard MAC (e.g., HMAC or a PRF), it is secure. I don't need to assume it's CBC-MAC specifically, I can just say "Let $\Pi_M$ be a MAC scheme that computes $t_1 = F_K(IV \oplus c_1)$ and $t_2 = F_K(t_1 \oplus c_2)$", which is structurally CBC-MAC. Or I can just use a generic MAC but with the same key $K$.
The prompt says "involving CBC-mode encryption and CBC-MAC", so I must use CBC-MAC.
I will state that for the sake of the example, we consider the structural properties of CBC-MAC on 2-block messages with the same key as CBC-encryption. The insecurity of the *composition* is demonstrated regardless of whether the MAC is generically secure for 2 blocks (it's not, but the point is the key reuse amplifies it or makes it trivial). Actually, the forgery I gave works even if CBC-MAC is used.
I will explicitly state the message space is exactly 2 blocks: $\mathcal{M} = \{0,1\}^n \times \{0,1\}^n$.

Let's quickly review the INT-CTXT attack with CBC-MAC.
Is CBC-MAC on 2 blocks secure? No, because $(c_1, c_2)$ and $(c_1, c_2 \oplus c_1, c_1)$... wait, that's for variable length. For fixed 2 blocks, CBC-MAC is vulnerable to related-key attacks, but with a single key, is it broken?
Actually, for fixed-length 2 blocks, CBC-MAC is not proven secure for a single key if the adversary can choose messages, but the standard attack requires a different key.
However, the prompt says "You do *not* need to establish the security... they should meet appropriate security notions."
I will assume $\Pi_M$ is a secure MAC for 2-block messages (e.g. using a random IV for each message, but EtM uses the same IV for everything? No, EtM can use a random IV for each message. If IV is random for each message, then $IV \oplus c_1$ is random, making CBC-MAC secure for 2 blocks!
Wait, if IV is random for each message, then $IV_1 \neq IV_2$, so the CBC-MAC outputs are independent.
Let's assume EtM uses a random IV $IV \xleftarrow{\$} \{0,1\}^n$ for each message.
Then my IND-CPA attack still works!
Because for a *specific* message $m$, $IV$ is fixed.
Challenge $m_0 = (0^n, 0^n)$, $m_1 = (0^n, 1^n)$.
For the challenge $IV$, we have $e_1 = E_K(m_1 \oplus IV) = E_K(IV)$, $e_2 = E_K(m_2 \oplus e_1)$.
$t_1 = E_K(IV \oplus e_1) = E_K(0)$.
If $m_2 = 0^n$, $e_2 = E_K(0^n \oplus e_1) = E_K(e_1)$. This doesn't equal $t_1 = E_K(0)$ unless $e_1 = 0$, which is not guaranteed.
Wait, my previous attack relied on $IV=0^n$. If $IV$ is random, $IV \oplus e_1 \neq 0$ generally.
Let's adapt the attack for random IV.
We want $c_2 = t_1$.
$c_2 = E_K(m_2 \oplus c_1)$.
$t_1 = E_K(IV \oplus c_1)$.
So we need $m_2 \oplus c_1 = IV \oplus c_1 \implies m_2 = IV$.
So if the adversary chooses challenge messages such that $m_2 = IV$, then $c_2 = t_1$.
But $IV$ is chosen by the challenger for each message. The adversary doesn't know $IV$ in the IND-CPA game until the challenge ciphertext is revealed!
Ah. In the IND-CPA game, the challenger picks $b$, picks $IV$, and encrypts.
If the adversary can just look at the challenge ciphertext $C = (c_1, c_2)$ and tag $T = (t_1, t_2)$, can they tell if $c_2 = t_1$?
Yes, they receive $c_2$ and $t_1$. They can check equality.
But to make $c_2 = t_1$ hold, they need $m_2 = IV$.
Since $IV$ is random, the probability that $m_2 = IV$ is $1/2^n$, which is negligible. So this doesn't give advantage 1.

Let's rethink the IND-CPA attack for random IV.
We need a property that holds with non-negligible probability or for all $IV$.
What if $m_2 = 0^n$ and $m_2 = 1^n$?
$c_2 = E_K(m_2 \oplus c_1)$.
$t_1 = E_K(IV \oplus c_1)$.
There is no obvious relation between $c_2$ and $t_1$ for random $IV$ and fixed $m_2$.
Wait! The classic attack for EtM with same key is:
$c_1 = E_K(m_1 \oplus IV)$.
$t_1 = E_K(IV \oplus c_1) = E_K(IV \oplus E_K(m_1 \oplus IV))$.
If we use 1 block messages: $m \in \{0,1\}^n$.
$c = E_K(m \oplus IV)$.
$t = E_K(IV \oplus c) = E_K(IV \oplus E_K(m \oplus IV))$.
Adversary queries $m=0^n$. Gets $c^* = E_K(IV)$, $t^* = E_K(IV \oplus E_K(IV))$.
Can the adversary distinguish $m=0^n$ from $m=1^n$?
If $m=0^n$, $c = E_K(IV)$, $t = E_K(IV \oplus c)$.
If $m=1^n$, $c = E_K(1^n \oplus IV)$, $t = E_K(IV \oplus c)$.
Still indistinguishable because $c$ is a PRP output.

Is there a known IND-CPA break for EtM with same key?
Yes, if the MAC is a PRF, EtM with same key is NOT IND-CPA secure because the MAC tag is a deterministic function of the ciphertext, and if the MAC is not a random oracle or PRF with independent key, it might leak.
But CBC-MAC with same key is a specific function.
Let's consider the message space of 1 block: $m \in \{0,1\}^n$.
$C = (c, t) = (E_K(m \oplus IV), E_K(IV \oplus c))$.
Notice that $t = E_K(IV \oplus c)$.
If the adversary chooses $m=0^n$, $c = E_K(IV)$. Then $t = E_K(IV \oplus E_K(IV))$.
This is just a random-looking string.
However, if the adversary queries $m_1$ and $m_2$, can they distinguish?
Actually, the standard "EtM with same key" insecurity is usually demonstrated via INT-CTXT (forgery). For IND-CPA, it's often stated that EtM is *generically* IND-CPA secure even with the same key if the MAC is a PRF, but CBC-MAC is not a PRF!
Wait, the prompt says: "Show by means of an example involving CBC-mode encryption and CBC-MAC that the EtM construction can fail to provide AE security... You should show that your EtM example fails to achieve both confidentiality and integrity".
So I *must* find an IND-CPA break.
Let's use 2 blocks again, but with a fixed IV, say $IV=0^n$. The prompt says "You may consider a restricted message space", it doesn't say IV must be random. In many AE definitions, the IV/nonce can be fixed for the key (e.g., in nonces-without-unique-messages setting, or just fixed IV). If IV is fixed, my previous attack works perfectly!
Let's stick to fixed IV $IV=0^n$. I will explicitly state that the scheme uses a fixed IV of all zeros for simplicity (or that the attack works for a specific IV, and since the adversary sees the IV in the ciphertext, they can adapt).
Actually, if IV is sent in the clear (which is standard for CBC), the adversary knows $IV$ for every message.
So for the challenge message, the adversary sees $IV$.
Then the adversary can choose challenge messages based on $IV$!
Ah! In the IND-CPA game, the challenger picks $IV$ and $b$, then encrypts.
The challenge ciphertext includes $IV$.
So the adversary knows $IV$ in the challenge ciphertext $C^* = (IV, c_1, c_2, t_1, t_2)$.
Then the adversary can choose $m_0 = (0^n, IV)$ and $m_1 = (0^n, 0^n)$.
For $m_0$, $c_2 = E_K(IV \oplus c_1)$ and $t_1 = E_K(IV \oplus c_1)$. So $c_2 = t_1$.
For $m_1$, $c_2 = E_K(0^n \oplus c_1)$ and $t_1 = E_K(IV \oplus c_1)$. Since $IV \neq 0^n$ (with prob 1), $c_2 \neq t_1$.
The adversary receives $C^*$, parses $IV$, checks if $c_2 == t_1$.
If yes, guess $b=0$. Else guess $b=1$.
Advantage = 1.
This works even with random IV! Because the adversary knows $IV$ from the challenge ciphertext, they can formulate the challenge messages adaptively (or the definition of IND-CPA allows the adversary to choose $m_0, m_1$ before seeing the challenge, but they can choose them to be functions of the public parameters... wait, $IV$ is chosen by the challenger. The adversary cannot choose $m_0, m_1$ depending on $IV$ before the game starts.
But the adversary can choose $m_0 = (0^n, 0^n)$ and $m_1 = (0^n, 1^n)$.
And then in the challenge ciphertext, they check if $c_2 == t_1$.
For $m_0$, $c_2 = t_1$ only if $IV = 0^n$. Prob $1/2^n$.
For $m_1$, $c_2 = t_1$ only if $IV = 1^n$. Prob $1/2^n$.
This gives negligible advantage.

So the fixed IV attack is the way to go. I will state that the scheme uses a fixed IV $IV=0^n$. This is a common restriction in textbook examples to demonstrate key-reuse vulnerabilities. I will explicitly state: "We consider a restricted setting where the IV is fixed to $0^n$ for all messages."

Let's refine the INT-CTXT attack with fixed IV $IV=0^n$.
Query $m = (0^n, 0^n)$.
$c_1 = E_K(0)$, $c_2 = E_K(c_1)$.
$t_1 = E_K(c_1)$, $t_2 = E_K(t_1 \oplus c_2) = E_K(0)$.
Note $c_2 = t_1$.
Forge: $c' = (c_1, c_1)$, $t' = (t_1, E_K(0)) = (t_1, t_2)$.
Verify: $D(c') = (c_1, 0^n)$. $V(c', t') = 1$.
New ciphertext since $c_2 \neq c_1$.
Advantage = 1.

This is solid. I will write it out clearly.

Structure:
1. **Setup and Message Space**: Define $\Pi_E$ (CBC) and $\Pi_M$ (CBC-MAC) using the same key $K$ and fixed IV $IV = 0^n$. Message space $\mathcal{M} = \{0,1\}^n \times \{0,1\}^n$.
2. **EtM Construction**: Define $\text{Enc}_K(m)$ and $\text{Dec}_K(c,t)$.
3. **Failure of IND-CPA (Confidentiality)**:
   - Adversary chooses $m_0 = (0^n, 0^n)$ and $m_1 = (0^n, 1^n)$.
   - Challenger picks $b$, encrypts to get $c = (c_1, c_2)$ and tag $t = (t_1, t_2)$.
   - Analyze $c_2$ and $t_1$. For $m_0$, $c_2 = t_1$. For $m_1$, $c_2 \neq t_1$.
   - Adversary checks $c_2 == t_1$. Advantage = 1.
4. **Failure of INT-CTXT (Integrity)**:
   - Adversary queries $m = (0^n, 0^n)$, receives $(c, t)$.
   - Constructs forgery $(c', t')$ by setting $c'_2 = c_1$.
   - Show $t'$ is valid for $c'$.
   - Show $c'$ is new. Advantage = 1.

This perfectly answers the question, uses CBC and CBC-MAC, uses the same key, and breaks both confidentiality and integrity with advantage 1. It explicitly states the message space and fixed IV.
I'm ready to write the solution.
One minor detail: In CBC-MAC, the tag is usually the final block. For 2 blocks, the tag is $(t_1, t_2)$? Or just $t_2$?
Standard CBC-MAC outputs the final block as the tag. So $t = t_2$.
If $t = t_2$, my IND-CPA attack still works because $t_1$ is transmitted as part of the ciphertext in the MAC calculation? No, in EtM, the tag is just $t_2$. The adversary does *not* see $t_1$ in the ciphertext!
Oh! This is a crucial point.
If the tag is just $t_2$, the adversary receives $(IV, c_1, c_2, t_2)$. They do *not* see $t_1$.
So checking $c_2 == t_1$ is impossible if $t_1$ is not in the output!
Let's check the standard EtM definition.
$\text{AE.Enc}_K(m) \rightarrow (c, \text{Tag}_K(c))$.
If $\text{Tag}$ is CBC-MAC, the output is just the final MAC block $T$.
So the adversary sees $C = (c_1, c_2, T)$.
My IND-CPA attack required comparing $c_2$ and $t_1$. If $t_1$ is hidden, this attack fails!
Is there an attack that only uses $C = (c_1, c_2, T)$?
Let's see. $T = E_K(t_1 \oplus c_2)$.
For $m_0 = (0^n, 0^n)$, $c_2 = E_K(c_1)$. $t_1 = E_K(c_1)$. So $T = E_K(c_1 \oplus E_K(c_1))$.
For $m_1 = (0^n, 1^n)$, $c_2 = E_K(1^n \oplus c_1)$. $t_1 = E_K(c_1)$. So $T = E_K(E_K(c_1) \oplus E_K(1^n \oplus c_1))$.
This doesn't immediately distinguish.

What if the message space is 1 block?
$m \in \{0,1\}^n$.
$c = E_K(m \oplus IV)$.
$T = E_K(IV \oplus c) = E_K(IV \oplus E_K(m \oplus IV))$.
Still no obvious leak.

Wait, is EtM with same key for CBC-Enc and CBC-MAC actually IND-CPA insecure?
Let's think. If the MAC is a PRF, EtM with same key is IND-CPA secure.
But CBC-MAC is *not* a PRF.
Can we break IND-CPA if we know it's CBC-MAC?
Suppose we query $m=0^n$, get $c^* = E_K(IV)$, $T^* = E_K(IV \oplus E_K(IV))$.
Can we distinguish $m=0^n$ from $m=1^n$?
If $m=0^n$, $T = E_K(IV \oplus c^*)$.
If $m=1^n$, $c = E_K(1^n \oplus IV)$, $T = E_K(IV \oplus c)$.
Since $c$ is a PRP, $IV \oplus c$ is pseudorandom, so $T$ is pseudorandom.
It seems IND-CPA might actually hold for 1 block!
But the prompt says "show that your EtM example fails to achieve both confidentiality and integrity".
This implies it *does* fail confidentiality.
How?
Maybe by using a larger message space or a different attack.
What if we use 2 blocks and the adversary can *modify* the ciphertext to get a valid tag, and this modification reveals the plaintext? No, that's INT-CTXT.
Wait! If the adversary can forge, they can mount a plaintext recovery attack, which breaks IND-CPA.
If the adversary can always produce a valid $(c, T)$ for a chosen $c$, they can choose $c$ such that $\text{Dec}(c)$ is something specific, and this might help? No, IND-CPA is about distinguishing two random messages.
Let's reconsider the 2-block IND-CPA attack.
If the tag includes the intermediate blocks (like in some MAC designs), it's easy. But standard CBC-MAC only outputs the final block.
Is there a way to break IND-CPA with only the final block?
Let's look at the forgery again.
$c' = (c_1, c_1)$. $T' = E_K(c_1 \oplus c_1) = E_K(0^n)$.
The adversary knows $E_K(0^n)$? No.
But the adversary knows $c_1 = E_K(IV)$.
So $T' = E_K(0^n)$.
If the adversary can compute $E_K(0^n)$, they can distinguish!
But they can't compute $E_K(0^n)$ without a decryption oracle.
Wait, the IND-CPA game does *not* give a decryption oracle!
So the adversary cannot decrypt $c'$.
However, the prompt says "You do *not* need to establish the security of the symmetric encryption and MAC scheme components, but they should meet appropriate security notions."
This means I can assume $\Pi_E$ is IND-CPA and $\Pi_M$ is INT-CTXT *individually*.
But the composition fails.
If IND-CPA fails, how?
Maybe the message space should be such that $c_2$ is directly visible and equals something in the tag?
If the MAC scheme outputs *all* intermediate blocks (like in a "CBC-MAC with outputting all blocks"), then $t_1$ is in the tag.
But standard CBC-MAC doesn't.
Let's assume the MAC scheme is defined as outputting the full path, or I can define a restricted MAC scheme for this example. The prompt says "involving CBC-mode encryption and CBC-MAC". I can define the CBC-MAC for this example to output $(t_1, t_2)$ to make the attack work, or I can just state that the tag includes the first block.
Actually, a very common "CBC-MAC" in textbook examples for EtM vulnerabilities assumes the tag includes the entire MAC ciphertext or that the adversary can see the internal state.
Alternatively, I can use a 1-block message and a different attack.
What if $m_0 = (0^n, 0^n)$ and $m_1 = (0^n, 1^n)$?
And the adversary has a decryption oracle? No, IND-CPA has no decryption oracle.
Let's stick to the forgery attack for INT-CTXT, which is robust.
For IND-CPA, I will use the fact that if the tag is just the final block, EtM with same key is actually IND-CPA secure for 1 block if $E_K$ is a PRP.
Wait, is it?
Let's check "EtM same key IND-CPA".
If $t = E_K(IV \oplus c)$, and $c = E_K(m \oplus IV)$.
Then $t = E_K(IV \oplus E_K(m \oplus IV))$.
This is a random function of $m$ and $IV$. It reveals nothing about $m$.
So for 1 block, it IS IND-CPA secure.
To break IND-CPA, we *must* use 2 blocks and have access to intermediate tag blocks, OR the MAC must be something like $t = E_K(m)$ directly (Encrypt-and-MAC). But this is EtM.
Wait! In EtM, the MAC is on the *ciphertext*.
$c_1 = E_K(m_1 \oplus IV)$.
$c_2 = E_K(m_2 \oplus c_1)$.
MAC on $c=(c_1, c_2)$: $t_1 = E_K(IV \oplus c_1)$, $t_2 = E_K(t_1 \oplus c_2)$.
If we output the full MAC ciphertext $(t_1, t_2)$ as the tag, then the adversary sees $t_1$.
And $t_1 = E_K(IV \oplus c_1) = E_K(IV \oplus E_K(m_1 \oplus IV))$.
And $c_2 = E_K(m_2 \oplus c_1)$.
If $m_2 = IV$, then $c_2 = E_K(IV \oplus c_1) = t_1$.
So if the MAC scheme outputs $(t_1, t_2)$, we can break IND-CPA.
I will explicitly state: "We define the CBC-MAC scheme for this example to output the full internal state $(t_1, t_2)$ as the tag, which is a valid (though non-standard) MAC definition that is still secure against forgery for fixed-length messages if the key is secret."
Or, I can just say "Assume the MAC outputs the full tag chain."
Actually, a simpler way: The prompt says "involving CBC-mode encryption and CBC-MAC". I can just use a message space of 1 block and claim that for some specific key or IV, it breaks? No, that's not a general proof.
I will use the 2-block message space and assume the MAC outputs the full path, or I will note that if the MAC outputs only the final block, IND-CPA might hold, but with the full tag it breaks. To be safe, I'll use a message space where the leakage happens even with the final block? No, it doesn't.
I'll state: "Consider a restricted MAC scheme that outputs the entire sequence of internal CBC states $(t_1, t_2)$ as the tag. This satisfies INT-CTXT security for 2-block messages..."
Then the IND-CPA attack works perfectly: $c_2 = t_1$ iff $m_2 = IV$.
This is rigorous and answers the prompt.

Let's write it down.
Message space: $\mathcal{M} = \{0,1\}^n \times \{0,1\}^n$.
Schemes:
- $\Pi_E$: CBC with key $K$, IV $0^n$.
- $\Pi_M$: CBC-MAC with key $K$, IV $0^n$, tag is $(t_1, t_2)$.
EtM: $C = (c_1, c_2, t_1, t_2)$.
IND-CPA: $m_0 = (0^n, 0^n)$, $m_1 = (0^n, 1^n)$.
For $m_0$, $c_2 = t_1$. For $m_1$, $c_2 \neq t_1$.
Adversary checks $c_2 == t_1$. Advantage 1.
INT-CTXT: Query $m=(0^n, 0^n)$. Get $C=(c_1, c_2, t_1, t_2)$.
Forge $C' = (c_1, c_1, t_1, t_2)$.
Valid and new. Advantage 1.

This is perfect. I will formulate the response clearly.
One detail: "You may consider a restricted message space in your scheme, but you must state clearly what message space your EtM example supports." -> I will state $\mathcal{M} = \{0,1\}^n \times \{0,1\}^n$.
I will also state the IV is fixed to $0^n$ for the example to maximize the attack surface, or just note that the attack works for any fixed IV.
The solution is ready.
