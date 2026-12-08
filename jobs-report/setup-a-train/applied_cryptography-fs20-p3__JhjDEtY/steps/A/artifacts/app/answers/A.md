# Question A

A public-key encryption (PKE) scheme is a triple of algorithms \((\mathsf{KGen},\mathsf{Enc},\mathsf{Dec})\) with the following functions.

- \(\mathsf{KGen}(1^\lambda)\to(\mathsf{pk},\mathsf{sk})\): the key-generation algorithm is a randomized algorithm that takes as input the security parameter \(1^\lambda\) and outputs a public key \(\mathsf{pk}\) and a corresponding secret key \(\mathsf{sk}\). The public key defines the message space \(\mathcal M_{\mathsf{pk}}\) and ciphertext space \(\mathcal C_{\mathsf{pk}}\), and is made public; the secret key is kept private.

- \(\mathsf{Enc}_{\mathsf{pk}}(m)\to c\): the encryption algorithm may be randomized and takes as input the public key \(\mathsf{pk}\) and a message \(m\in\mathcal M_{\mathsf{pk}}\). It outputs a ciphertext \(c\in\mathcal C_{\mathsf{pk}}\). Only the public key is needed to encrypt.

- \(\mathsf{Dec}_{\mathsf{sk}}(c)\to m\) or \(\bot\): the decryption algorithm is typically deterministic and takes as input the secret key \(\mathsf{sk}\) and a ciphertext \(c\). It outputs either a message \(m\in\mathcal M_{\mathsf{pk}}\) or a special error symbol \(\bot\). Only the secret key holder should be able to decrypt.

Correctness means that decryption recovers the original message whenever encryption and decryption use matching keys. Formally, for every security parameter \(\lambda\), every key pair \((\mathsf{pk},\mathsf{sk})\leftarrow\mathsf{KGen}(1^\lambda)\), and every message \(m\in\mathcal M_{\mathsf{pk}}\),

\[
\Pr\!\left[\mathsf{Dec}_{\mathsf{sk}}\bigl(\mathsf{Enc}_{\mathsf{pk}}(m)\bigr)=m\right]=1,
\]

where the probability is over any randomness used by \(\mathsf{KGen}\) and \(\mathsf{Enc}\) (and, if applicable, \(\mathsf{Dec}\)). In many definitions one allows a negligible error probability, but the essential requirement is that decryption succeeds with overwhelming probability for all honestly generated keys and all valid messages. Equivalently, an honestly produced ciphertext must decrypt to the message that was encrypted, except possibly with negligible probability.
