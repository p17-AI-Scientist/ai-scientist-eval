The source address is **not** the problem:  
\[
129.132.254.12 \in 129.132.0.0/16,
\]
so the initial SSH SYN packet from the client to TCP port 22 matches rule 2 and is accepted as a `NEW` connection.

The problem is that rule 2 only accepts packets in state `NEW`. Once the TCP connection is being set up or is established, subsequent packets from the client are in state `ESTABLISHED`, not `NEW`. There is no input rule that accepts `ESTABLISHED` or `RELATED` traffic. Therefore:

1. The client’s first SYN is accepted by rule 2.
2. The server replies with SYN-ACK.
3. The client’s ACK and later SSH data packets are classified as `ESTABLISHED`, not `NEW`.
4. They do not match rules 3–7, so they reach rule 8 and are dropped:
   \[
   -A INPUT -i eth0 -j DROP
   \]

Thus the TCP connection cannot complete, or an already established SSH session breaks as soon as the firewall rules are applied, because its packets are no longer `NEW`.

The fix is to add a stateful rule such as
```iptables
-A INPUT -i eth0 -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
```

Additionally, rule 9 is malformed:
```iptables
-A OUTPUT -i eth0 -j ACCEPT
```
The `-i` option is an input-interface option and is not valid in the `OUTPUT` chain; it should be `-o eth0` if an output-interface restriction is intended. If the default `OUTPUT` policy were `DROP`, this malformed rule would also prevent the server’s SSH replies from leaving. But even with a permissive `OUTPUT` policy, the missing `ESTABLISHED,RELATED` acceptance on `INPUT` alone is enough to prevent SSH login.
