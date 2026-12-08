We need answer E. Need craft rigorous example EtM with same key CBC encryption and CBC-MAC fails both confidentiality and integrity. Need define message space restricted. Need attacks advantages. Need ensure components appropriate security notions when separate keys? Or components meet appropriate security notions? Statement: "You do not need to establish security of symmetric encryption and MAC scheme components, but they should meet appropriate security notions." Need show EtM with same key fails both confidentiality and integrity. Need construct.

Classic key reuse CBC encryption and CBC-MAC. Need design message space that causes MAC tag equals last ciphertext block? Let's recall.

CBC encryption of message M = M1...M_l (blocks) with IV random? CBC-MAC with same key over ciphertext? EtM: C = CBC-Enc_K(M) with IV, T = CBC-MAC_K(C) perhaps including IV? If use same key, relation can leak. Need find attack.

Simplest: Use CBC encryption with fixed IV = 0 and CBC-MAC over ciphertext? If encryption uses same key and fixed IV, first ciphertext block C1 = E_K(M1 xor IV) = E_K(M1). CBC-MAC over ciphertext computes tag chaining. But need relation.

Alternatively choose CBC encryption with zero IV and CBC-MAC over plaintext? EtM MAC over ciphertext. We need same key. There is known issue: If Enc is CBC with IV=0 and MAC is CBC-MAC, EtM with same key and message space single block? Then ciphertext C1=E_K(M1), tag T = CBC-MAC(C1) = E_K(C1 xor 0)= E_K(E_K(M1)). Not equal. Could attacks? Maybe not immediate. If MAC includes IV? Hmm.

Need demonstrate both confidentiality and integrity fail. We can design restricted message space and maybe encryption variant intentionally vulnerable under key reuse but individually secure with independent keys. Need be creative.

Known result: CBC encryption and CBC-MAC with same key can break EtM if message space permits certain structures. Actually there's classic attack on MAC-then-encrypt? Let's derive.

We need EtM: C = Enc_K(M) (CBC with random IV maybe), T = MAC_K(C) (CBC-MAC over C). Same key. We need produce valid new ciphertext and distinguish.

Consider CBC encryption with zero IV for one-block messages: C = E_K(M). CBC-MAC over ciphertext single block: T = E_K(C) = E_K(E_K(M)). Not easy.

If MAC includes IV and ciphertext? CBC-MAC over IV||C: T = E_K(E_K(IV) xor C1) ... For single-block C, T = E_K(E_K(IV) xor C1). Since C1=E_K(M xor IV). If IV=0, T = E_K(E_K(0) xor E_K(M)). Not simple.

Maybe choose CBC encryption with random IV and CBC-MAC over plaintext? EtM requires MAC over ciphertext, but maybe can define MAC on C? Need same key relation.

Alternative: Use CBC-MAC as encryption? Need exploit same key to set ciphertext that is a fixed point? Let's search memory.

There is known example: Encrypt-then-MAC with same key is insecure when encryption = CBC and MAC = CBC-MAC. Attack: If message space is two blocks and encryption uses IV=0, then for M = (M1,M2), ciphertext C=(C1,C2) with C1=E(M1), C2=E(M2 xor C1). MAC on ciphertext C = (C1,C2) is T=E(E(E(0?)... Actually CBC-MAC over C with IV 0: T=E(C2 xor E(C1)) = E(E(M2 xor C1) xor E(C1)). Not straightforward but maybe can create same tag? Need integrity.

Maybe choose MAC defined as CBC-MAC over the plaintext? But EtM's MAC must be over ciphertext. We can define MAC scheme that is CBC-MAC over input (which is ciphertext). The input to MAC is ciphertext. Same key. Attack could leverage ciphertext blocks.

Suppose encryption is CBC with IV=0 and message space one block. Then C1=E_K(M1). MAC over C1 gives T=E_K(C1). Then (C1,T) = (E(M), E(E(M))). Adversary sees (C,T). Could it forge for a different ciphertext? Need find C' such that T'=E_K(C') known? Given C and T=E(C). If choose C'=T=E(C), then T'=E(T)=E(E(C)) unknown. If choose C'=something? We know T = E(C), so pair (C, E(C)) is valid for MAC on ciphertext C. For a new ciphertext (C', T') we need T'=E(C'). We can set C'=C? not new. Need use C as message? We know T=E(C), and if choose C'=T? Need E(T). Unknown. But maybe encryption of some message? We have C=E(M). Cannot compute E(C) except T. So (C,T). Could forge ciphertext (T, ?). Hmm.

If ETM ciphertext is (C,T). To forge, need new (C',T') valid: T'=E(C'). We know E(C)=T. So choose C'=C? old. To create new pair with C' equal to known E(x)? We know E(C)=T. But need C' = T? Then T'=E(T). Unknown. If we can get encryption oracle for message M' such that C(M')=T? Since T=E(C), if message space allows M'=C? Encryption of M'=C gives C'=E(C)=T. Then tag on ciphertext C'=T is E(T). We can obtain by encrypting C? Wait encryption oracle on M'=C returns ciphertext C'=E(C)=T and tag T'=E(C')=E(T). That's just a normal query. Need forge new valid not queried. If query M gives C. Query M'=C gives C'=T. We know tag E(T). But that's valid for ciphertext T. Not forge.

Confidentiality: With one-block and deterministic CBC zero IV, not IND-CPA. But requirement encryption IND-CPA. Use random IV. Need maybe restricted message space but encryption randomized.

Maybe use CBC encryption with random IV and CBC-MAC over ciphertext including IV. Need exploit same key. There might be relation: For one-block message, C1 = E_K(M1 xor IV). MAC input (IV,C1). Tag T = E_K(C1 xor E_K(IV))? If CBC-MAC over IV||C1: first chaining E_K(IV), then T=E_K(C1 xor E_K(IV)). Substitute C1=E(M xor IV), not simple.

Could choose special message structure to cause tag = IV? Need.

Maybe choose encryption scheme: CBC with IV = first block? Restricted messages. Or define MAC on ciphertext using CBC-MAC with IV = 0. Key reuse may allow decryption oracle? Hmm.

The problem likely expects classic attack: EtM with same key, CBC encryption and CBC-MAC; use message space of two blocks where M1 = M2? Let's find known "key reuse between CBC encryption and CBC-MAC" attacks.

There is known attack when using same key for CBC encryption and CBC-MAC: If MAC is computed over plaintext with CBC-MAC and encryption is CBC with IV=0, then message M and M xor etc. But EtM over ciphertext? Wait some textbooks say using same key in EtM is not obviously safe but there is an attack on CBC encryption and CBC-MAC if message space is restricted? Let's search memory internally.

Classic exercise: Show that EtM with same key for CBC encryption and CBC-MAC is not secure. Maybe due to a "collision" if IV equals last ciphertext block? EtM: C = IV || C_1...C_l. MAC = CBC-MAC(C) with same key. Suppose encryption uses a random IV, and the MAC includes IV. Then an attacker can choose ciphertext where IV equals some MAC chaining value. But adversary sees valid C and T. It can truncate/reorder? Need forge.

Consider CBC-MAC over C = (IV, C1,...,Cl) with IV included as first block and zero initial vector. Tag T = E_K(C_l xor ... E_K(C1 xor E_K(IV))). For encryption, C_i = E_K(M_i xor C_{i-1}) with C_0=IV. Thus C1 = E_K(M1 xor IV). Notice E_K(IV) appears in MAC; C1 = E_K(M1 xor IV), not E_K(IV) unless M1=0. If M1=0 allowed, C1 = E_K(IV). Then MAC chaining after first two blocks: E_K(C1 xor E_K(IV)) = E_K(0) (since C1=E(IV)). This yields known value E_K(0). Could attack? If message starts with zero block, tag compresses zero. Hmm.

If message M1=0, C1=E_K(IV). Then MAC over (IV,C1,...): first z1=E(IV)=C1, then z2=E(C1 xor C1)=E(0). It doesn't depend on IV except C1. Tag after remaining blocks maybe. Could create different IV/ciphertext with same tag? Need.

Alternatively if message has block M_i = previous ciphertext? Because encryption C_i = E(M_i xor C_{i-1}). MAC on ciphertext has chaining E(C_i xor z_{i-1}). If M_i = z_{i-1} xor C_{i-1}? Then C_i = E(z_{i-1}). Hmm.

Could exploit to make MAC chaining value equal encryption chaining value by choosing plaintext block equal MAC chaining value xor previous ciphertext? But adversary can choose plaintext. If it queries a message with such structure, then the ciphertext block equals E_K(z_{i-1}), which may be the next MAC chaining if MAC input block equals z_{i-1}? To forge, need construct.

Maybe simpler: Design restricted message space with fixed IV? But encryption must IND-CPA. Could use CBC with random IV, but restrict messages to two blocks and first block constant? Still IND-CPA for second block? If first block fixed, encryption C1=E(fixed xor IV), randomized, C2=E(M2 xor C1). This can be IND-CPA if IV random. Then same key attack?

Let's attempt find explicit collision/forge for CBC with random IV and CBC-MAC. Let message M = (M1,...,M_l). Encryption uses random IV R: C0=R, C_i=E(M_i xor C_{i-1}). Ciphertext C=(C0,C1,...,Cl). MAC over C (including C0) with CBC-MAC zero IV: tag T = E(C_l xor E(C_{l-1} xor ... E(C0)...)). Let H_i = E(C_i xor H_{i-1}) with H_{-1}=0, H_0=E(C0). T=H_l. Encryption has relation C_i = E(M_i xor C_{i-1}). So E(C_i xor H_{i-1}) = ? If H_{i-1}=C_{i-1}, then MAC chaining H_i=E(C_i xor C_{i-1}) =? Not equal M_i xor C_{i-1}? No.

If choose M_i such that M_i xor C_{i-1} = C_i xor H_{i-1}, then C_i = H_i? Since both E inputs equal. Specifically if M_i = C_i xor H_{i-1} xor C_{i-1}. But M_i chosen before C_i known? In attack after seeing C, can modify? For forgery, we can create new ciphertext by altering blocks. H_i unknown but can compute if know key? no. But may set relations by message choice before.

Wait there is a known "CBC-MAC collision" if plaintext includes ciphertext differences. Maybe not.

Maybe choose MAC as CBC-MAC with IV = encryption IV? Or use same IV? If EtM computes T = CBC-MAC_K(C) with IV equal to encryption IV? That may cause obvious: CBC-MAC over C=(IV,C1...), and encryption first block C1=E(M1 xor IV). If MAC's first block is IV and then C1, then H1=E(C1 xor E(IV)). Encryption C1=E(M1 xor IV). If choose M1=0, C1=E(IV), so H1=E(E(IV) xor E(IV))=E(0). Tag = ... This may let forge by different IV? Let's explore.

Need demonstrate EtM fails confidentiality and integrity. Maybe can construct very simple by choosing restricted message space and using CBC encryption with IV=0? But then encryption not IND-CPA. They ask components should meet appropriate security notions. "You do not need to establish security ... but they should meet appropriate security notions." So encryption must be IND-CPA. If fixed IV, not. Unless message space single block and key used once? No.

Can use randomized CBC encryption and CBC-MAC. Need attacks.

Alternative: Design message space such that CBC encryption is IND-CPA but EtM leaks due to MAC tag. For confidentiality failure, we can use deterministic MAC output related to plaintext because same key. In E&M example, MAC tag deterministic function of plaintext. Here MAC over ciphertext can leak plaintext because same key maybe. Need show straightforward relation.

Could use restricted message space where plaintext equals IV? Or first block zero causing tag to reveal something. For CBC encryption with random IV, if M1 = 0, then C1 = E_K(IV). MAC over C includes C0=IV and C1=E(IV). Then first MAC chaining z1 = E(C1 xor E(IV)) = E(0), constant independent of IV. So tag after one-block message M=(0) becomes T = z1 = E(0)? Wait if message space single block and plaintext fixed 0, no confidentiality. But if two blocks: M=(0, M2). C0=IV, C1=E(IV), C2=E(M2 xor C1). CBC-MAC over (C0,C1,C2):
z0=E(C0)=E(IV)=C1.
z1=E(C1 xor z0)=E(C1 xor C1)=E(0)=:D constant.
z2=T=E(C2 xor D)=E(E(M2 xor C1) xor D). Does this leak? C2 depends on C1; T maybe deterministic function of M2? Since C1 random, T maybe not trivial. But could distinguish? Maybe compare tags for M2=0? If M2=0, C2=E(0 xor C1)=E(C1)=z0? Hmm z0=E(IV)=C1, not E(C1). Wait C2=E(M2 xor C1). If M2=0, C2=E(C1). Then T=E(E(C1) xor E(0)). Not obvious.

Could design message space so tag equals a ciphertext block, enabling confidentiality attack. E.g., for message M=(0, something), T = ? Need relation.

Let's systematically derive CBC encryption and CBC-MAC same key. Let K fixed. Define E(x)=CBC PRP. Encryption of M=(M1,...,Mn) with IV R:
C0=R
C_i = E(M_i ⊕ C_{i-1}) for i=1..n.
Ciphertext C=(C0,C1,...,Cn).
MAC of C with CBC-MAC zero IV:
Z0 = E(C0)
Z_i = E(C_i ⊕ Z_{i-1}) for i=1..n.
T=Z_n.

If M1=0, then C1=E(C0)=Z0. Then Z1=E(C1⊕Z0)=E(0)=D.
Then for i≥2, Z_i = E(C_i ⊕ Z_{i-1}). Encryption C_i = E(M_i ⊕ C_{i-1}). If we can ensure M_i ⊕ C_{i-1} = C_i ⊕ Z_{i-1}, i.e., M_i = C_i ⊕ Z_{i-1} ⊕ C_{i-1}. Not chosen.

But maybe choose M_i = M? no.

What if M2 = C0? Can't since C0 random unknown.

We can consider adversary selecting messages adaptively. It can query, see ciphertext, then craft a related message to cause a tag relation? For confidentiality, standard IND-CPA adversary can query messages and compare challenge. It can use oracle to learn functions.

Could use M=(0, M2). Encryption C=(R, E(R), E(M2⊕E(R))). Tag T = E( E(M2⊕E(R)) ⊕ E(0) ). Let D=E(0). Since E(R) is random-looking (R random => E(R) random), C2=E(M2⊕S) where S=E(R) random. Tag T=E(C2⊕D). So T is E(E(M2⊕S)⊕D). For fixed M2, T is a deterministic function of random S. Can an adversary distinguish M2 values by tags? Maybe yes if it can compute? Without key, E is PRP; tag is random function of random S. For two candidate M2, distributions of T might be indistinguishable if E is PRP. But maybe choose M2 values that make C2 = D? Need M2⊕S = E^{-1}(D). Unknown.

Maybe confidentiality failure can be demonstrated not necessarily generic attack but specific key relation with a chosen message space that makes encryption non-IND-CPA due to deterministic tag. Need craft message space two values where tag reveals plaintext using same key relation.

Simpler: Use CBC encryption with random IV and output includes IV. Use MAC = CBC-MAC over ciphertext but with IV set to first ciphertext block? Same. Need find M such that tag equals IV or some known function of M.

What if message space is two blocks and M2 = M1 ⊕ IV? IV random not allowed.

Could restrict message space such that M consists of a single block equal to the IV? But plaintext cannot depend on random IV unless encryption queries choose IV? Nonce-based? Hmm.

Maybe use nonce-based CBC where IV = nonce chosen by adversary for encryption but challenge nonce fresh. Then adversary controls IV. This can enable relations. But IND-CPA nonce-based: challenge nonce not used. Adversary can choose nonce for queries and maybe set IV. For EtM, encryption with nonce N as IV. MAC over (N,C). Same key. Then adversary can choose N to cause relations. This is promising. But problem says CBC-mode encryption and CBC-MAC; could use random IV. Nonce-based allowed? We can state.

If attacker controls IV for encryption oracle (nonce-respecting), can choose IV such that first block M1 xor IV = C? Need know. For a query, choose IV = M1 xor X where X desired? Actually C1=E(M1 xor IV). Attacker can set IV to make C1=E(0)=D, a fixed unknown? Not know D but can get via query with M1=IV? If choose IV=M1, C1=E(0)=D. Then ciphertext first block D. MAC over C includes IV and C1. If IV=M1, C1=D. Then MAC z0=E(IV), z1=E(D xor E(IV)). Not simple. But can obtain D as ciphertext block. Since D=E(0) could be used in forging.

If choose IV = M1, C1=E(0)=D. Then if we have another message where plaintext block equals 0? The ciphertext block D appears. MAC chaining uses E(C0) etc.

Maybe exploit ability to choose IV so that C0 = M1? If IV=M1. Then encryption input first block M1⊕IV=0, output C1=D. So ciphertext starts (M1, D). MAC over (M1,D,...): z0=E(M1), z1=E(D xor E(M1)). No known relation.

If choose IV = M1 ⊕ D? C1=E(D). Need D unknown but could learn as C1 from query IV=M1. Then query with IV = M2 ⊕ D to force C1=E(D). But D is E(0), known from first query. This gives chosen IV to force first ciphertext block equal to some known value. Could construct forgery? Hmm.

Actually nonce-based CBC with chosen nonce: if adversary can choose IV, it can make encryption of M with IV produce arbitrary first ciphertext block that is an encryption of chosen value, by setting IV = M1 ⊕ x where x is desired E input. But it doesn't know E inverse. It can set C1=E(x) for known x by choosing IV = M1 ⊕ x. It learns C1. It can make same C1 in another encryption by same x.

This may enable EtM attack: Use encryption oracle to get a ciphertext C and tag T. Then modify IV to make a new ciphertext that is valid? Suppose have C=(IV,C1,...,Cl) valid with tag T. We can construct C'=(IV',C1,...?) such that MAC chaining same? Since MAC over ciphertext includes IV. If change IV, first MAC chaining changes, so tag changes. If we can set IV' so that E(IV') = E(IV)? IV'=IV only. Need.

Maybe choose IV such that MAC input has collision. Since MAC is CBC-MAC, collision if we have two different prefixes with same chaining. We can use encryption relation to create collision in MAC over ciphertext. For example, if C1 = E(IV) then MAC first chaining z1 after C0,C1? Wait if IV and C1 with C1=E(IV), then z0=E(IV)=C1, z1=E(C1⊕z0)=E(0)=D. If we have another pair (IV', C1') with C1'=E(IV') also, then z0'=C1', z1'=E(0)=D. So any ciphertext whose first ciphertext block equals E(IV) gives same MAC chaining D after first two blocks. C1=E(M1⊕IV). C1=E(IV) iff M1=0. So if first plaintext block is 0, then after processing IV and C1, MAC chaining is D. Thus all messages with M1=0 have MAC internal chaining D after first two blocks, independent of IV/C1. This is a collision! Great.

Then if we have two messages both starting with 0 and same remaining suffix, their MAC tags are same? Let's see: For M=(0, S) with ciphertext C=(IV, E(IV), C_rest). MAC over C: after C0=IV, C1=E(IV): z1=D. Then process rest C2... as usual. If two messages M=(0,S) and M'=(0,S) but different IV, ciphertexts C and C' differ in IV and C1, but after first two blocks chaining D. The remaining ciphertext blocks for same S? C2 = E(S1 ⊕ C1), so depends on C1, thus differ. So not same rest. The suffix ciphertext not same. But if message length just one block? Then tag D independent of IV. That means for message M=(0), tag always D for all IV. This leaks that plaintext is 0? But message space can include 0 and 1. If one-block messages M=0 vs M=1. For M=0, tag D constant across random IV. For M=1, tag = E(E(1⊕IV) ⊕ E(IV))? Not constant. We can test by requesting two encryptions with different IVs: if tags equal => plaintext 0. But IND-CPA adversary gets one challenge, cannot request same plaintext twice? It can query encryptions before challenge. For challenge M0=0, M1=1, get (IV,C,T). It cannot tell whether T is D? It can learn D by querying M=0 (if allowed) and observe tag? If it queries M=0, gets a tag D (constant). Then challenge: if T equals D, b=0, else b=1. Yes! Since D fixed for all encryptions of 0 with any IV. The adversary can query M=0 in pre-challenge to get D (or multiple to confirm). Then challenge M0=0, M1=1. If challenge tag = D then 0 else not. For M1=1, tag equals D only negligibly (since PRP). Thus IND-CPA broken. Great. Need ensure encryption scheme IND-CPA on message space {0,1}? CBC with random IV for one-block messages: C=(IV,E(M⊕IV)). With random IV, this is IND-CPA (it's essentially one-time pad plus PRP). Yes.

But note if message space includes two messages of length one block, and M=0 vs 1. Encryption IND-CPA with random IV is fine. MAC is CBC-MAC over ciphertext including IV. With same key, EtM tag for M=0 is D=E(0) constant? Let's compute carefully: M one block (0). Encryption: C0=IV, C1=E(0⊕IV)=E(IV). Ciphertext C=(C0,C1). MAC over C using CBC-MAC with zero IV: First block C0: z0=E(C0)=E(IV)=C1. Second block C1: z1=E(C1⊕z0)=E(C1⊕C1)=E(0)=D. Tag T=z1=D. Yes constant independent of IV. For M=1: C1=E(1⊕IV), tag T=E(C1⊕E(IV)). Not constant. Could it equal D for some IV? Equation E(E(1⊕IV)⊕E(IV))=E(0). Since E is permutation, equivalent E(1⊕IV)⊕E(IV)=0, i.e., E(1⊕IV)=E(IV), impossible because IV≠1⊕IV and E injective. Wait for any IV, 1⊕IV ≠ IV, so E(1⊕IV)≠E(IV). Thus E(1⊕IV)⊕E(IV) ≠0, so tag ≠ E(0)=D. Actually tag cannot equal D for any IV. Great! So perfect distinguishing: if T=D then M=0 else M=1. Need know D. Adversary can obtain D by encrypting M=0 (one query) and reading tag (which is D). If M=0 not allowed as pre-query? It can query any message including 0. Yes. Then challenge. Advantage 1. Thus confidentiality completely broken. Excellent.

Now integrity failure. Need show EtM with same key fails INT-CTXT. Use same message space one-block? Need forge a new valid ciphertext. We know for M=0, ciphertext (IV, E(IV)) and tag D=E(0). This is valid. Can we construct another ciphertext that decrypts successfully with same tag D or another known tag? We need new (C*,T*) not previously returned. Message space one block: valid ciphertext under EtM is (IV, C1, T) with C1=E(M⊕IV), T=E(C1⊕E(IV)). We want forge without key. We can use encryption oracle and maybe known relation.

For M=0, T=D=E(0). Could we create ciphertext (C0', C1') such that MAC tag is D and decrypts to something (maybe not in message space? INT-CTXT only requires decryption not bottom; message space? Usually CCA/CTXT considers any ciphertext, decryption may output any M in message space or maybe just not bottom. If message space restricted, valid ciphertext must decrypt to a message in space? Usually decryption returns M if valid, and security requires adversary produce new ciphertext that decrypts to something (not necessarily in space? If restricted, decryption could reject outside). We can target another valid plaintext in space, e.g., M=1.

We need forge an EtM ciphertext for M=1 perhaps using encryption of M=0 and known D. For M=1, valid ciphertext (IV', C1'=E(1⊕IV'), T'=E(C1'⊕E(IV'))). Hard.

But maybe there is trivial forgery: Since tag for M=0 is D=E(0), and first ciphertext block? We have C=(IV,E(IV),D). Can we create (IV', C1', D) for a different IV' such that decryption succeeds? For tag D to be valid, MAC over (IV',C1') must equal D. Condition: E(C1'⊕E(IV'))=D=E(0) => C1'⊕E(IV')=0 => C1'=E(IV'). Then decryption of C1' with IV' gives M = E^{-1}(C1')⊕IV' = IV'⊕IV'=0. So any IV', C1'=E(IV') yields plaintext 0 and tag D. But C1'=E(IV') is exactly obtained if encryption of 0 with IV' gives (IV', E(IV')). So cannot forge new ciphertext for M=0 without querying IV'. But in INT-CTXT, if we have one valid ciphertext for M=0 with IV, can we choose different IV and C1'=E(IV') without knowing E? We don't know E(IV') for new IV'. But we can query encryption of 0 with IV' to get it; but then that ciphertext was returned, not forgery. Could use the known C1=E(IV) from first query as C1' and choose IV'=IV? old. Need new pair (IV', C1') satisfying C1'=E(IV'). We know one pair (IV, E(IV)) from oracle. Cannot generate a new pair without another query. But maybe use existing ciphertext block from another message? For M=1 query gives C1=E(1⊕IV2). If choose IV'=1⊕IV2, then E(IV')=C1. So a pair (IV'=1⊕IV2, C1). We know C1 but not E(IV')? Wait E(IV')=E(1⊕IV2)=C1 indeed since C1=E(1⊕IV2). So (IV', C1) satisfies C1=E(IV'). Thus tag D is valid for ciphertext (IV', C1), decrypting to 0. Is this new? It may not have been returned as encryption of 0; we know IV' from query of M=1 with IV2. So we can forge an EtM ciphertext for M=0 using a ciphertext block from an encryption of M=1! Let's check.

Query encryption of M=1 with random IV2. Receive C=(IV2, C1=E(1⊕IV2), T=...). Let IV'=1⊕IV2. Let C1'=C1=E(1⊕IV2)=E(IV'). Then consider ciphertext (IV', C1', T'=D=E(0)). For tag D to be the correct EtM tag, MAC over (IV',C1') = E(C1'⊕E(IV')) = E(C1'⊕C1')=E(0)=D. Decryption: M = D_{K}^{CBC}(C1' with IV') = E^{-1}(C1')⊕IV' = (1⊕IV2)⊕(1⊕IV2)=0. So it decrypts to 0. Is this ciphertext returned by oracle? We queried M=1 with IV2, returned (IV2,C1,T). The forged is (IV',C1,D) with IV'=1⊕IV2. Could it equal a previous encryption of 0? We may not have queried M=0 with IV'. But we need know D. Get D by querying M=0 with some IV3 (returns tag D). Then forge using M=1 query. Need ensure forged not in set. It differs from M=1 returned because IV'≠IV2 (since 1≠0). It might equal M=0 query if we choose IV3=IV'? We can avoid by choosing random IV2 and not querying M=0 with that IV'; or if random IV, collision negligible. In nonce-based, we can choose distinct. For randomized IV, probability negligible. But we can make deterministic: after M=1 query, compute IV'=1⊕IV2. If we haven't queried M=0 with that IV (we can query M=0 with different IV3), then forged is new. Since IV2 random, IV' unlikely equal IV3. Good. This is a valid INT-CTXT forgery. Nice! Let's verify tag D known: query M=0 with any IV3, get (IV3, E(IV3), D). D=E(0). In nonce-based, can query M=0 with nonce/IV3. Then query M=1 with IV2. Forge (IV'=1⊕IV2, C1=E(1⊕IV2), D). This decrypts to 0 and MAC valid. Is (IV',C1,D) previously returned? It could coincide with M=0 query if IV3=IV' and C1=E(IV3). Our M=0 query returned C1=E(IV3) and tag D. If IV3=IV', then C1=E(IV')=E(1⊕IV2) equals the C1 from M=1? Wait if IV3=1⊕IV2, then M=0 query's ciphertext first block E(IV3)=E(1⊕IV2)=C1. So forged equals the M=0 query ciphertext. To avoid, choose IV3 ≠ 1⊕IV2. For nonce-based, choose two distinct nonces. For random IV, after getting IV2, choose IV3 different (can choose? Random IV is generated by encryption, not controlled by adversary maybe; but we can make second query and if collision negligible; for a concrete attack we can wait/choose? In randomized encryption, IV is random, but we can query M=0 multiple times; with high probability one has IV3 not equal. Or simpler use nonce-based CBC with chosen nonce. The problem didn't require nonce-based; we can specify our EtM example uses CBC encryption with a random IV, and for the attack we can use the fact that IV2 and IV' are public; query M=0 with a fresh random IV3. Probability IV3=IV' negligible. Thus advantage ≈1. Or we can define encryption with explicit nonce input (nonce-based) to make deterministic attack. Since AE often nonce-based. To be clean, we can state our example is nonce-based CBC: encryption takes a nonce N as IV (nonce-respecting). The message space one block {0,1}. Then adversary chooses distinct nonces for queries, no collision. That's acceptable. But the question says "CBC-mode encryption" not necessarily nonce. We can use random IV and note negligible collision or choose IV controlled? Let's present with nonce-based CBC to avoid probability; mention randomized variant gives advantage 1-negl.

Need define EtM scheme clearly. Let block cipher E_K: {0,1}^n -> {0,1}^n. Message space: single block M∈{0,1}^n, maybe restricted to {0,1}? For confidentiality attack using M=0 vs 1 we need distinguish; if message space {0,1} padded to n bits. We can state message space \mathcal M = {0,1} encoded as n-bit blocks, e.g. 0^n and 1||0^{n-1}. But our algebra M=1 and M=0. Better use two n-bit messages 0 and 1 (or 0^n and e1). Let M∈{0,1}^n but restrict to {0,1} represented as n-bit blocks 0^n and 1^n? Need XOR with IV. If M is 0^n or 1^n, then 1⊕IV means block with all ones xor IV, not necessarily 1. In earlier algebra used M=1 as integer? For equation E(1⊕IV) and to avoid equality need M≠0 as block. We can use M=0^n and M=Δ where Δ is any nonzero block (e.g., 0^{n-1}1). Then for M=Δ, C1=E(Δ⊕IV). Tag T=E(C1⊕E(IV)). Could T=D? Need C1=E(IV) iff Δ⊕IV=IV iff Δ=0, false. So E(Δ⊕IV)≠E(IV), so C1≠E(IV), hence C1⊕E(IV)≠0, so T≠D. Good. Use block notation: messages are one block, restricted to {0^n, Δ} with Δ≠0^n. For confidentiality, query 0^n to learn D, challenge between 0^n and Δ, distinguish by tag D. For integrity, use M=Δ query to forge M=0^n: Let IV'=Δ⊕IV2. Then C1=E(Δ⊕IV2)=E(IV'). Tag D=E(0^n) valid for M=0^n under IV'. Yes.

Need define MAC: CBC-MAC over the entire ciphertext including IV. Since ciphertext has IV and one block. For block cipher E_K. MAC input C=(C0,C1) two blocks. CBC-MAC zero IV:
z0=E_K(C0)
z1=E_K(C1⊕z0)
T=z1.
This is standard CBC-MAC on two-block messages. For one-block plaintext, ciphertext is two blocks including IV. Good.

Encryption: nonce-based CBC with nonce N as IV: C0=N, C1=E_K(M⊕N). If randomized, N random. We can present nonce-based. Key generation: single K used for both encryption and MAC. K random key for block cipher.

Need message space: \mathcal M = {0^n, Δ} where Δ≠0^n (one n-bit block). Actually for EtM encryption, associated nonce? If nonce-based, message space plus nonce. The EtM scheme supports messages of one block, with nonce supplied. The problem says "You may consider a restricted message space in your scheme, but state clearly what message space your EtM example supports." We can state \mathcal M = {0^n, Δ} (single block) and nonces in {0,1}^n with nonce-respecting encryption. If using randomized, message space same and IV random. Which is better? Nonce-based AE often has nonce. But original context may assume symmetric encryption with random. To be safe, describe both: "We use nonce-based CBC encryption with nonce N as IV; if one insists on randomized encryption, replace N by a fresh random IV, and the attacks hold with overwhelming probability/ advantage 1-negl." But final answer should be clear and rigorous. Could also make randomized attack deterministic by adversary can choose? In randomized encryption, adversary cannot choose IV, but can use obtained IV2 to set IV'=Δ⊕IV2. For forging, need D from query M=0. We can choose which query to use after seeing IVs? The sequence: Query M=0 to get IV3 and D. Query M=Δ to get IV2 and C1. Forge IV'=Δ⊕IV2. If IV'=IV3, then forged equals the M=0 query? It would have C1'=E(IV') = E(IV3). But the M=Δ query gives C1=E(Δ⊕IV2)=E(IV'). If IV'=IV3, then C1=E(IV3), which equals the M=0 query's C1. Then (IV',C1,D) equals the M=0 query ciphertext, so not a forgery. Probability IV3=IV' is 2^{-n} if IV random. To avoid, we can query M=0 multiple times and pick one with IV3≠IV'. Since after seeing IV2, we could query M=0 until different, but in INT-CTXT game queries are adaptive; we can first query M=Δ, get IV2, compute IV', then query M=0 with random IV until IV3≠IV'. Each query has collision prob 2^{-n}; need maybe one query enough high probability. To get certainty, not possible with random. But we can define nonce-based to make deterministic. The question likely permits nonce-based? It just says CBC-mode encryption. Many AE schemes are nonce-based. I'll use nonce-based and mention randomized variant.

Need also show confidentiality attack advantage. For nonce-based EtM, adversary can choose nonce. It queries encryption of 0^n with some nonce N1; receives tag D=E(0^n). Then challenge (M0=0^n, M1=Δ) with fresh nonce N* not reused. Receives (N*,C*,T*). If T*=D output 0 else 1. For M0=0^n, T*=D exactly. For M1=Δ, T*≠D for any nonce because E(Δ⊕N*)≠E(N*) (since Δ≠0 and E injective), so T*=E(E(Δ⊕N*)⊕E(N*)). Could this be D? D=E(0), so need E(Δ⊕N*)⊕E(N*)=0, i.e., E(Δ⊕N*)=E(N*), contradict injectivity as Δ⊕N*≠N*. Thus T*≠D. So advantage 1 (perfect). Note the challenge nonce N* fresh, but even if reused? It just can't reuse N* before? We used N1; choose N* different. Fine.

Integrity attack advantage 1: Adversary chooses nonce N0 to query M=0^n, receives (N0, C0=E(N0), D=E(0)). It chooses distinct nonce N1 to query M=Δ, receives (N1, C1=E(Δ⊕N1), T1). Now set N*=Δ⊕N1. Let C*=C1. Let T*=D. The forged ciphertext is (N*,C*,T*). Check:
- MAC over (N*,C*) with same key: z0=E(N*)=E(Δ⊕N1)=C1=C*. z1=E(C*⊕z0)=E(C1⊕C1)=E(0)=D=T*. So valid tag.
- Decryption with nonce N*: M = E^{-1}(C*)⊕N* = E^{-1}(E(Δ⊕N1))⊕(Δ⊕N1) = (Δ⊕N1)⊕(Δ⊕N1)=0^n. So decrypts successfully.
- Is (N*,C*,T*) previously returned? It is not the M=Δ query because nonce N1≠N* (since Δ≠0). It is not the M=0 query because nonce N0; need ensure N* ≠ N0. Since adversary controls nonces in nonce-based, it can choose N0 and N1 such that N0≠Δ⊕N1. For example, choose N1 arbitrary, then choose N0 distinct from N1 and Δ⊕N1. There are many nonces. So new. Thus INT-CTXT win with advantage 1. Great.

Need mention components meet appropriate security notions? The block cipher E is PRP. CBC encryption with random/nonce IV on message space {0^n, Δ} is IND-CPA? For nonce-based one-block CBC: C0=N given, C1=E(M⊕N) with fresh N. If nonce unique, this is essentially deterministic encryption of M⊕N where N random/unique; IND-CPA secure if E is PRP? For one query challenge, given N, C1=E(M_b⊕N). Since N chosen fresh and not used, M_b⊕N are two distinct inputs to PRP (because M0≠M1). PRP security gives indistinguishability. Yes. CBC-MAC on two-block messages is UF-CMA? Standard CBC-MAC is secure for fixed-length messages (all ciphertexts are two blocks) if E is PRP. But note MAC input is (N,C1), two blocks. Fixed length two blocks. So CBC-MAC with zero IV on fixed-length two-block messages is sUF-CMA? Standard CBC-MAC for fixed-length messages is sUF-CMA? It is UF-CMA for fixed-length; strong unforgeability? For a PRF MAC, if deterministic, sUF-CMA and UF-CMA equivalent? Not exactly: strong unforgeability requires no new tag on previously queried message. For deterministic MAC, any valid tag on a previously queried message must equal the previous tag (since deterministic), so new tag impossible unless collision? Actually if MAC deterministic, a "new" valid tag for a queried message would have to differ from returned tag but verify; verification checks equality to Tag, so impossible. Thus UF-CMA implies sUF-CMA for deterministic MACs? If adversary outputs (M,T) with M queried but T≠Tag(M), Vfy fails because deterministic verifier checks T=Tag(M). So yes sUF-CMA same as UF-CMA for deterministic MAC. Standard CBC-MAC on fixed-length messages is UF-CMA assuming PRP. We don't need establish. We can state components (with independent keys) meet appropriate notions: CBC encryption with fresh IV is IND-CPA; CBC-MAC on fixed-length two-block messages is sUF-CMA. But key reuse breaks.

Need be careful: The EtM example uses same key K for both CBC encryption and CBC-MAC. The MAC key and encryption key are identical. We can define KGen outputs K for block cipher. The components if used with independent keys? Encryption uses K_E, MAC uses K_M, both keys for E. With same K, attacks. The MAC is CBC-MAC on ciphertext (two blocks). The message space of EtM is one n-bit block from {0^n,Δ} plus nonce. Associated data none.

Need possibly present as randomized CBC instead of nonce-based to align with "CBC-mode encryption". The problem doesn't mention nonce. Many symmetric encryption schemes use random IV. Could present randomized version and give advantages 1 and 1-negl. But question asks "giving details of attacks and adversarial advantages". They might expect concrete. Nonce-based is acceptable? The problem context AE maybe nonce-based? The earlier questions used nonce optional. It says "CBC-mode encryption and CBC-MAC". Could use random IV; we can handle. To be safe, I can present the scheme with a random IV and note attacks achieve advantage 1 - 2^{-n} (or can be made deterministic with nonce-based). Let's decide.

If I present nonce-based, someone might object that CBC-mode encryption typically uses random IV and not nonce. But AE schemes often nonce-based. The question doesn't forbid nonce. I can explicitly say "Use nonce-based CBC encryption, taking the nonce as IV; this is standard in AE. Equivalently, one may view the nonce as a fresh random IV." Then give attacks. That is robust.

Could present both: "For definiteness use nonce-based; if randomized IV is required, choose fresh IV and the same attacks work with overwhelming probability." That satisfies.

Need also discuss "fails to achieve both confidentiality and integrity" with adversarial advantages against both notions. For confidentiality, IND-CPA advantage 1. For integrity, INT-CTXT advantage 1. Need define Adv formulas maybe.

Let's outline final answer:

- Let E_K be block cipher, n-bit blocks.
- Message space: \mathcal M = {0^n, Δ} for fixed Δ∈{0,1}^n\{0^n}. Nonce space {0,1}^n, nonce-respecting. (If randomized, IV random and ignore nonce.)
- Key: single K for both.
- Encryption EtM:
  - For message M one block and nonce N: C0=N, C1=E_K(M⊕N). Ciphertext C=(C0,C1).
  - Tag T = CBC-MAC_K(C) with IV 0: z0=E_K(C0), T=E_K(C1⊕z0).
  - Output (N,C1,T) or (C,T) with N included.
- Decryption: verify T via CBC-MAC on (N,C1); if valid, compute M=E_K^{-1}(C1)⊕N, else ⊥.

- Note components: CBC encryption with fresh nonce is IND-CPA; CBC-MAC on two-block fixed-length messages is sUF-CMA if E is PRP. But same key.

Confidentiality attack:
1. Query oracle on M=0^n with any nonce N0. Receive (N0, C1^{(0)}=E(N0), T^{(0)}). Compute D=T^{(0)}. Since M=0: C1=E(N0), z0=E(N0)=C1, T=E(C1⊕z0)=E(0)=D. D independent of N0.
2. Challenge with M0=0^n, M1=Δ under fresh nonce N*. Receive (N*,C*,T*).
3. If T*=D output b'=0 else b'=1.
- If b=0, T*=D always.
- If b=1, C*=E(Δ⊕N*). z0=E(N*). Since Δ≠0, Δ⊕N*≠N*, so by permutation E(Δ⊕N*)≠E(N*), hence T*=E(C*⊕z0)=E(E(Δ⊕N*)⊕E(N*))≠E(0)=D. (Because if equal, injectivity gives E(Δ⊕N*)⊕E(N*)=0, contradiction.) Thus b'=1. So advantage 1.

Integrity attack:
1. Choose nonces N0,N1 with N0≠N1 and N0≠Δ⊕N1. Query M=0 with N0, get (N0,C0=E(N0),D=E(0)). Query M=Δ with N1, get (N1,C1=E(Δ⊕N1),T1). (We only need D and C1.)
2. Set N*=Δ⊕N1, C*=C1, T*=D. Output (N*,C*,T*).
- Valid tag: CBC-MAC on (N*,C*) gives z0=E(N*)=E(Δ⊕N1)=C1=C*; then T'=E(C*⊕z0)=E(0)=D=T*. So verification succeeds.
- Decryption: E^{-1}(C*)⊕N* = (Δ⊕N1)⊕(Δ⊕N1)=0^n, so not ⊥.
- New: N*≠N1 because Δ≠0, so not the M=Δ query. N*≠N0 by choice, so not the M=0 query. Thus not among previous ciphertexts. Therefore INT-CTXT adversary wins with probability 1, advantage 1.

Need maybe discuss "both confidentiality and integrity" not just one. Good.

Potential issue: In EtM scheme, the ciphertext includes N and C1 and T. For MAC, we included N as first block. The encryption oracle returns (N,C1,T). The adversary can parse. Good.

Need mention if randomized IV: N is replaced by a random IV; the confidentiality attack still works (D known; for b=1 T≠D for all IV). The integrity attack needs N*≠N0; probability collision at most 2^{-n} per query; can repeat, so advantage 1-negl. This addresses.

Let's craft final answer elegantly, with rigorous reasoning. Use Markdown with LaTeX. Since final answer is saved as file, no extra. Include clear statements.

Need be mindful "You do not need to establish security of the symmetric encryption and MAC scheme components, but they should meet appropriate security notions." We should explicitly state that with independent keys, encryption is IND-CPA and MAC is sUF-CMA under PRP assumption. Maybe phrase: "Assume E is a secure block cipher (PRP). Then CBC encryption with fresh IV on one-block messages is IND-CPA, and CBC-MAC on fixed two-block messages is sUF-CMA. I do not prove these standard facts." Good.

Let's include note that CBC-MAC over ciphertext is on two blocks (IV,C1), fixed length, so no length-extension issue.

Let's decide on Δ notation. Let Δ=0^{n-1}1. Message space \mathcal M={0^n,Δ}. For nonce-based, nonces arbitrary distinct. If randomized, use random IV.

Need maybe mention "associated data empty" to be complete. Fine.

Let's write final answer.