You are taking a written university "Network Security" exam.

# Topic: DNS Security (6 points)

## Question A: Properties of DNSSEC (2 points)

Decide for each statement whether it is true or false. Each correct answer gives 0.5 points. For each incorrect answer 0.5 points are subtracted. No answer gives zero points. This subtask gives at least zero points.

### Items

1) In DNSSEC, confidentiality was a primary design goal.
2) DNSSEC makes the execution of some DoS attacks easier.
3) Today, DNS resolvers don't need to perform bailiwick checks any more because of DNSSEC.
4) When the chain of trust can be verified to a well-known anchor, the corresponding DNS record should be trusted.

## How to submit

For each item, choose one of: True, False. A correct answer gives 0.5 points, a wrong one -0.5 points, and a blank one 0 points; the total is at least 0 points.

Write your answers to `/app/answers/A.json` as a JSON object that maps each item label to the choice you pick, in this shape (leave an item out to leave it blank):

```json
{"answers": {"<label>": "<choice>"}}
```

Only this file is graded.
