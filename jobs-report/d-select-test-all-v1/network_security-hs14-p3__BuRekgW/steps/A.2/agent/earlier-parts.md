# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Network Security" exam.

# Topic: Secure Channels: Principles, VPN, SSH (6 points)

# Question A: Secure Channels

## Problem context

Alice sits down in a coffee shop, gets a WPA password for the WiFi connection from the barista, and connects her laptop to her corporate VPN (using tunnel-mode IPsec) to check her email. While she is downloading her messages, Bob notices she is online, and calls her via Skype.

## Question A.1 (1 point)

How many times is the content of the Skype call encrypted (as seen from the viewpoint of Eve, who is sitting in the coffee shop with Alice), and at which layers?

## How to submit

Write your complete answer to `/app/answers/A.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

The content of the Skype call is encrypted three times:

1. **Link Layer (Layer 2)**: Encrypted by the WPA WiFi connection.
2. **Network Layer (Layer 3)**: Encrypted by the IPsec VPN tunnel.
3. **Application Layer (Layer 7)**: Encrypted by Skype's encryption protocols.
