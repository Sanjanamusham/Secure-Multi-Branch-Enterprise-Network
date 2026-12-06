\# SecureBranch – Security Implementation



\## 1. Introduction



Network security is important because it helps protect devices, users, and information from unauthorized access.



In the SecureBranch project, several basic security features are implemented using Cisco Packet Tracer.



The main security features are:



1\. VLAN Segmentation

2\. Switch Port Security

3\. Secure Shell (SSH)

4\. Access Control Lists (ACLs)

5\. Network Traffic Inspection



This document explains what each feature does and how it is used in the project.



\## 2. VLAN Segmentation



\### What is a VLAN?



A VLAN (Virtual Local Area Network) divides a physical switch network into separate logical networks.



Devices in different VLANs are separated at Layer 2 unless routing is configured between them.



\### Why are VLANs used?



Imagine an office with Finance, HR, and IT departments.



If all devices are placed in one network, managing and controlling communication can become difficult.



VLANs allow the administrator to separate departments into different logical networks.



\### VLANs in SecureBranch



| Location | VLANs |

|---|---|

| Hyderabad | VLAN 10 – Finance, VLAN 20 – HR |

| Bengaluru | VLAN 30 – IT, VLAN 40 – Finance |

| Chennai | VLAN 50 – Network, VLAN 60 – Operations |



\### Security benefit



VLANs provide network separation. However, VLANs alone do not control all communication between networks.



ACLs can be used to apply additional traffic restrictions.



\## 3. Switch Port Security



\### What is port security?



Port security is a switch feature that helps control which devices can connect through selected switch access ports.



It can use MAC addresses to identify devices connected to a port.



\### Why is it useful?



For example, an administrator may want to prevent unknown devices from being connected to an office network through an access port.



Port security can help enforce restrictions on selected ports.



\### Implementation in SecureBranch



Port security configuration is included in the switch configuration files.



The relevant files are:



\- `Configurations/SW1-HQ.txt`

\- `Configurations/SW2-BLR.txt`

\- `Configurations/SW3-CHN.txt`



Verification screenshots are available in the `Screenshots` folder.



\### Useful verification command



```text

show port-security

```



This command displays port security information on supported switch platforms.



\## 4. Secure Shell (SSH)



\### What is SSH?



SSH stands for Secure Shell.



It is a protocol used to access and manage network devices remotely through an encrypted connection.



\### Why use SSH instead of Telnet?



Telnet does not encrypt the management session. SSH provides encryption, helping protect login credentials and management traffic.



\### SSH implementation in SecureBranch



SSH is configured on all three routers.



The configuration includes:



\- A local user account named `netadmin`.

\- The domain name `securebranch.local`.

\- SSH version 2.

\- Local authentication on VTY lines.

\- SSH as the permitted remote access transport.



\### Useful verification command



```text

show ip ssh

```



This command checks the SSH service status and version.



\### Learning point



When managing routers remotely, use SSH instead of Telnet wherever possible.



\## 5. Access Control Lists (ACLs)



\### What is an ACL?



An Access Control List is a set of rules used to permit or deny network traffic.



ACLs help administrators control communication between different networks.



\### Why are ACLs useful?



Consider an office where the administrator wants to restrict communication between selected departments.



An ACL can allow some traffic and deny other traffic based on conditions such as:



\- Source IP address.

\- Destination IP address.

\- Protocol.

\- Port number.



\### ACLs implemented in SecureBranch



| Router | ACL Name | Purpose |

|---|---|---|

| R1-HQ | HQ-HR-RESTRICTION | Restricts selected traffic from the HR network toward the Finance network |

| R2-BLR | BLR-IT-RESTRICTION | Restricts traffic from the IT network toward the Finance network |

| R3-CHN | CHN-OPS-RESTRICTION | Restricts selected traffic from the Operations network toward the other Chennai network |



The ACLs are applied inbound on the relevant router subinterfaces.



\### Important ACL concept



ACL rules are processed in order.



The router checks the rules from top to bottom. When a packet matches a rule, that rule determines whether the packet is permitted or denied.



An ACL can therefore allow specific traffic while blocking other traffic.



\## 6. Network Traffic Inspection



\### What is Wireshark?



Wireshark is a network protocol analyzer.



It captures and displays network packets so that users can inspect network communication.



\### Why is it used?



Wireshark can help beginners understand:



\- Source and destination IP addresses.

\- Network protocols.

\- Packet communication.

\- Request and response traffic.

\- Basic network troubleshooting.



\### Use in SecureBranch



Wireshark was used in the Kali Linux environment to capture network traffic.



The screenshot is available at:



`Screenshots/15-Wireshark-Traffic-Capture.png`



\## 7. Python Network Monitoring



The project also includes a Python script for basic service availability monitoring.



File:



`Python-Automation/network\_monitor.py`



The script checks an HTTP service hosted on the Kali Linux virtual machine.



The monitoring process records whether the service is:



\- ONLINE

\- OFFLINE

\- ONLINE again after recovery



\### Why is monitoring important?



Network monitoring helps administrators identify service availability problems.



For example, if a monitoring script detects that a service is unreachable, the administrator can investigate the server, network connection, or service.



\### Monitoring evidence



The following screenshots show the monitoring tests:



\- `Screenshots/16-Python-Monitor-Online.png`

\- `Screenshots/17-Python-Monitor-Offline.png`

\- `Screenshots/18-Python-Monitor-Recovery.png`



The log files are stored in:



\- `logs/monitor.log`

\- `Test\_results/Python-Monitor-Results.log`



\## 8. Security Learning Summary



| Security Feature | What It Helps With |

|---|---|

| VLAN Segmentation | Separating network departments |

| Port Security | Controlling devices on selected access ports |

| SSH | Secure remote management |

| ACLs | Controlling network traffic |

| Wireshark | Inspecting captured network traffic |

| Python Monitoring | Checking service availability |



\## 9. Important Note



These features demonstrate basic network security practices in a learning environment.



They do not replace a complete enterprise security solution. A production network may also require firewalls, centralized authentication, logging, monitoring, patch management, backups, and other security controls.

