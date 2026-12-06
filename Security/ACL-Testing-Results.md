\# SecureBranch – ACL Testing and Verification Results



\## 1. Introduction



This document explains how Access Control Lists (ACLs) were tested in the SecureBranch project.



An ACL is used to permit or deny network traffic based on configured rules.



After configuring an ACL, it is important to test whether the expected traffic is allowed or blocked.



The project includes three ACL tests:



1\. Hyderabad – HR and Finance

2\. Bengaluru – IT and Finance

3\. Chennai – Operations and Network



\## 2. Hyderabad – HQ-HR-RESTRICTION



\### Network details



| Item | Value |

|---|---|

| Router | R1-HQ |

| ACL Name | HQ-HR-RESTRICTION |

| Source Network | 192.168.11.0/24 (HR) |

| Destination Network | 192.168.10.0/24 (Finance) |



\### Expected behaviour



\- Finance-to-HR ping should succeed.

\- The ICMP echo-reply traffic from HR toward Finance is permitted.

\- Other traffic matching the HR-to-Finance restriction is denied.



\### Test result



The Finance-to-HR ping test succeeded.



The ACL is configured to permit the ICMP echo-reply traffic required for the ping response while restricting other matching HR-to-Finance traffic.



\### Screenshot evidence



`Screenshots/10-HQ-ACL-Verification.png`



\## 3. Bengaluru – BLR-IT-RESTRICTION



\### Network details



| Item | Value |

|---|---|

| Router | R2-BLR |

| ACL Name | BLR-IT-RESTRICTION |

| Source Network | 192.168.20.0/24 (IT) |

| Destination Network | 192.168.21.0/24 (Finance) |



\### Expected behaviour



\- IT-to-Finance traffic should be blocked.

\- Other traffic should be handled according to the remaining ACL rules.

\- The IT device should still be able to reach its local default gateway.



\### Test result



The IT-to-Finance ping test did not succeed.



The IT device was able to reach its default gateway.



This demonstrates that the local gateway was reachable while the tested IT-to-Finance communication was restricted.



\### Screenshot evidence



`Screenshots/11-BLR-ACL-Verification.png`



\## 4. Chennai – CHN-OPS-RESTRICTION



\### Network details



| Item | Value |

|---|---|

| Router | R3-CHN |

| ACL Name | CHN-OPS-RESTRICTION |

| Source Network | 192.168.31.0/24 (Operations) |

| Destination Network | 192.168.30.0/24 (Network) |



\### Expected behaviour



\- ICMP echo-reply traffic from Operations toward the other Chennai network is permitted.

\- Other traffic matching the Operations-to-network restriction is denied.

\- Remaining traffic is handled according to the final ACL rule.



\### Test result



The tested source-to-Operations ping was blocked.



The source device could still reach its local gateway.



The result demonstrates the effect of the configured ACL restrictions. The direction of a ping test and the direction of its reply must be considered when interpreting ACL results.



\### Screenshot evidence



`Screenshots/12-CHN-ACL-Verification.png`



\## 5. Allowed and Blocked Ping Tests



Ping uses ICMP to check whether another device can be reached.



A successful ping normally indicates that the ICMP request and response were able to travel between the two devices.



A failed ping does not always mean that a device is offline. An ACL or firewall may be blocking the traffic.



\### Allowed ping test



An allowed ping test demonstrates communication that is permitted by the network configuration.



Screenshot:



`Screenshots/13-Allowed-Ping-Test.png`



\### Blocked ping test



A blocked ping test demonstrates communication that is restricted by a security rule.



Screenshot:



`Screenshots/14-Blocked-Ping-Test.png`



\## 6. ACL Verification Commands



The following commands are useful when checking ACL configuration and activity on Cisco routers.



\### Display the running configuration



```text

show running-config

```



\### Display access lists



```text

show access-lists

```



\### Display interface information



```text

show ip interface brief

```



\### Display routing information



```text

show ip route

```



These commands help an administrator inspect the configuration and investigate connectivity problems.



\## 7. Understanding the Results



When testing an ACL, remember these points:



1\. Check the source and destination IP addresses.

2\. Check the direction in which the ACL is applied.

3\. Check whether the ACL permits or denies the required protocol.

4\. Check the order of ACL rules.

5\. Check the routing table.

6\. Test the local default gateway separately.

7\. Compare the actual result with the expected result.



\### Important concept: Ping request and reply



A ping test uses two ICMP message types:



\- Echo Request – Sent by the device starting the ping.

\- Echo Reply – Sent by the destination device in response.



These messages travel in opposite directions.



An ACL can permit one direction and deny another. Therefore, it is important to understand both the request and reply paths when troubleshooting ping failures.



\## 8. Final Testing Summary



| Location | ACL | Test | Observed Result |

|---|---|---|---|

| Hyderabad | HQ-HR-RESTRICTION | Finance to HR ping | Successful |

| Bengaluru | BLR-IT-RESTRICTION | IT to Finance ping | Blocked |

| Bengaluru | BLR-IT-RESTRICTION | IT to local gateway | Successful |

| Chennai | CHN-OPS-RESTRICTION | Tested source-to-Operations ping | Blocked |

| Chennai | CHN-OPS-RESTRICTION | Source to local gateway | Successful |



\## 9. Learning Outcomes



By completing these tests, beginners can understand:



\- How ACLs control network communication.

\- Why ACL direction matters.

\- How ICMP echo requests and replies work.

\- Why a local gateway test is useful.

\- How to verify ACLs using Cisco commands.

\- Why configuration and testing should always be performed together.



\## 10. Conclusion



ACL testing is an important part of network security.



In SecureBranch, ACLs are used to demonstrate how selected communication between departments can be controlled.



The tests show why network administrators must verify both allowed and blocked traffic instead of relying only on configuration commands.



The screenshots and configuration files in this repository provide practical evidence of the implementation.

