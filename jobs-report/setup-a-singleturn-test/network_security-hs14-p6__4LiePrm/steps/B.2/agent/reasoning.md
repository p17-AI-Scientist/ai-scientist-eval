We need to answer B.2 statements true/false.

Let's recall certificate transparency (CT) facts:

CT is a system for public logging of TLS certificates. It does not solve root CA abuse directly; it's about detecting mis-issuance. So statement 1: "CT is the solution to root CA abuse." Not exactly true; it's not a solution to root CA abuse, but helps detect. So false.

Statement 2: "CT documents all issued certificates." CT logs contain certificates that are submitted by CAs and others, but not necessarily all certificates; some may not be logged (e.g., not complying or private). So false.

Statement 3: "A malicious CA can prevent another CA from publishing an issued certificate to a CT log." CT logs are independent; any CA can submit certificates, but a malicious CA cannot prevent another CA from publishing, unless they control the log. Typically logs accept any submissions but may reject; but a malicious CA cannot directly prevent another CA. So false.

Statement 4: "CT makes the CA accountable for mis-issued certificates." Yes, CT provides transparency so mis-issuance can be detected and CA held accountable. So true.

Thus answers: 1 false, 2 false, 3 false, 4 true.

We need JSON with mapping.

Output file path is /app/answers/B.2.json but just provide content. In required format:

{
  "answers": {
    "1": "False",
    "2": "False",
    "3": "False",
    "4": "True"
  }
}

Make sure proper JSON.