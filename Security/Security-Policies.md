\# SecureBranch – Network Security Policies



\## 1. Purpose



This document describes the basic network security policies implemented in the SecureBranch project.



The purpose of these policies is to demonstrate how an administrator can separate networks and control communication between selected departments.



These policies are implemented using VLANs, switch port security, SSH, and Access Control Lists (ACLs).



\## 2. VLAN Separation Policy



Different departments are placed in separate VLANs.



The VLAN design is:



| Branch | VLAN | Network |

|---|---:|---|

| Hyderabad | 10 – Finance | 192.168.10.0/24 |

| Hyderabad | 20 – HR | 192.168.11.0/24 |

| Bengaluru | 30 – IT | 192.168.20.0/24 |

| Bengaluru | 40 – Finance | 192.168.21.0/24 |

| Chennai | 50 – Network | 192.168.30.0/24 |

| Chennai | 60 – Operations | 192.168.31.0/24 |



\*\*Policy:\*\* Keep different departments in separate logical networks to make network management and traffic control easier.



\## 3. Switch Port Security Policy



Switch port security is configured on selected switch access ports.



\*\*Policy:\*\* Only approved devices should be allowed to use protected switch access ports, according to the configured port security settings.



\*\*Reason:\*\* This helps reduce the risk of unauthorized devices connecting to the internal network.



\## 4. Secure Remote Management Policy



SSH is enabled on all three routers.



The project uses:



\- Local username: `netadmin`

\- Domain name: `securebranch.local`

\- SSH version: 2

\- Local authentication on VTY lines



\*\*Policy:\*\* Use SSH for remote router management instead of unencrypted Telnet access.



\*\*Reason:\*\* SSH encrypts the remote management session.



\## 5. Access Control Policy



ACLs are used to restrict selected communication between networks.



The project includes three ACL policies.



\### 5.1 Hyderabad – HR and Finance



ACL name: `HQ-HR-RESTRICTION`



Source network: `192.168.11.0/24`



Destination network: `192.168.10.0/24`



\*\*Policy:\*\* Permit ICMP echo-reply traffic from HR toward Finance so that replies to permitted ping requests can return. Deny other traffic matching the HR-to-Finance restriction. Other traffic is handled by the remaining ACL rules.



\*\*Reason:\*\* Demonstrate how an administrator can restrict communication in one direction while allowing the required ping response.



\### 5.2 Bengaluru – IT and Finance



ACL name: `BLR-IT-RESTRICTION`



Source network: `192.168.20.0/24`



Destination network: `192.168.21.0/24`



\*\*Policy:\*\* Deny traffic from the IT network toward the Finance network. Other traffic is handled by the remaining ACL rules.



\*\*Reason:\*\* Demonstrate how an administrator can restrict communication between selected departments.



\### 5.3 Chennai – Operations and Network



ACL name: `CHN-OPS-RESTRICTION`



Source network: `192.168.31.0/24`



Destination network: `192.168.30.0/24`



\*\*Policy:\*\* Permit ICMP echo-reply traffic from Operations toward the other Chennai network, deny other traffic matching the Operations-to-network restriction, and permit remaining traffic according to the final ACL rule.



\*\*Reason:\*\* Demonstrate how an ACL can allow a required response while restricting other communication.



\## 6. Network Testing Policy



After applying a security rule, the administrator should test both permitted and denied communication.



The tests should include:



\- Communication that is expected to succeed.

\- Communication that is expected to be blocked.

\- Connectivity to the local default gateway.

\- ACL verification on the router.



\*\*Policy:\*\* Do not assume that an ACL works just because it appears in the configuration. Verify its behaviour through testing.



\## 7. Security Policy Summary



| Feature | Policy |

|---|---|

| VLANs | Separate departments into logical networks |

| Port Security | Restrict devices on selected access ports |

| SSH | Use encrypted remote management |

| HQ ACL | Restrict selected HR-to-Finance traffic |

| BLR ACL | Block IT-to-Finance traffic |

| CHN ACL | Restrict selected Operations-to-network traffic |

| Testing | Verify allowed and blocked communication |



\## 8. Important Note



These policies are implemented for learning and demonstration purposes.



Actual company security policies should be based on business requirements, approved access rules, risk assessments, and regular security reviews.

