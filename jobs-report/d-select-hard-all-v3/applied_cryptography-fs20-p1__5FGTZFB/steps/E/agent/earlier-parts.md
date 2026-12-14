# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 4

## Question D (4 points)

Define the syntax and correctness of a nonce-based MAC scheme in terms of its constituent algorithms (KGen, Tag, Vfy).

## How to submit

Write your complete answer to `/app/answers/D.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

# Nonce-Based MAC Scheme Definition

## Algorithms

### 1. Key Generation Algorithm (KGen)

**Syntax**:
```
KGen : {} → (K ∈ {0,1}^k)
```

**Correctness**:
- The output K must be a uniformly random string of length k
- The algorithm must be deterministic given a fixed seed (if used)

### 2. Tagging Algorithm (Tag)

**Syntax**:
```
Tag : {0,1}^k × {0,1}^n × N → T
  where:
  - K is the key from KGen
  - M is the message to be tagged
  - N is the nonce (unique for each message)
  - T is the tag output
```

**Correctness**:
- For any fixed key K and nonce N, Tag must be a function
- The output tag T must be of fixed length
- The algorithm must be efficient to compute

### 3. Verification Algorithm (Vfy)

**Syntax**:
```
Vfy : {0,1}^k × {0,1}^n × N × T → {0,1}
  where the inputs are the same as for Tag, plus T
```

**Correctness**:
- Vfy(K, M, N, Tag(K, M, N)) = 1 for all K, M, N
- For any K, M1 ≠ M2, N, if Tag(K, M1, N) = Tag(K, M2, N) then Vfy must output 0
- The algorithm must be efficient to compute

## Security Considerations

- The scheme must be strongly unforgeable: given access to Tag oracle, an adversary cannot produce a valid tag for a new message
- Nonces must be unique to prevent existential forgeries
- The security reduces to the underlying PRF security as shown in Question A

## Connection to Question A

The nonce-based MAC scheme defined above builds upon the PRF-based MAC concept from Question A by adding nonce handling:

1. The Tag algorithm now includes a nonce N as an additional input parameter
2. The Vfy algorithm must verify both the message and the nonce
3. The security reduction to the underlying PRF still holds, as the nonce ensures each message-tag pair is unique even for repeated messages

This addition of nonces provides additional security guarantees against certain types of attacks while maintaining the strong unforgeability property proven in Question A.
