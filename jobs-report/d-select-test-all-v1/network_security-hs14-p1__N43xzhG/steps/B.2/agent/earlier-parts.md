# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 2

# Question B: Vulnerability Lifecycle

## Problem context

Fill in each blank with one of the following terms: creation, disclosure, discovery, exploit, patch available, patch installed.

## Question B.1 (1 point)

Pre-disclosure risk is the time between _____ and _____.

## How to submit

Write your complete answer to `/app/answers/B.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Vulnerability Lifecycle — Question B.1

**Pre-disclosure risk is the time between *discovery* and *disclosure*.**

## Reasoning

In standard vulnerability lifecycle models (e.g., CERT Vulnerability Newness, NIST frameworks), the vulnerability lifecycle proceeds through the following phases:

1. **Creation** — A vulnerability is introduced into the software (e.g., a coding defect).
2. **Discovery** — A researcher, attacker, or other party discovers the vulnerability.
3. **Disclosure** — The vulnerability is publicly announced to the community.
4. **Exploit** — Exploits are published or actively used in attacks.
5. **Patch available** — A vendor releases a fix.
6. **Patch installed** — Users apply the patch.

The term *pre-disclosure* means "before disclosure." Specifically, **pre-disclosure risk** refers to the period after a vulnerability has been **discovered** (so at least one party is aware of it and could exploit it) but before it has been publicly **disclosed**. During this window, defenders lack broad awareness of the vulnerability while attackers who know about it could exploit it — hence this is a period of elevated risk.

This is distinct from the earlier period (creation to discovery), during which the vulnerability is completely unknown and no one is actively aware of the risk. The pre-disclosure window is the responsible-disclosure period and represents a focused, known-but-not-yet-public risk phase.
