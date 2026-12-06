\# SecureBranch – Network Architecture



\## 1. Introduction



This document explains the network architecture used in the SecureBranch project.



The network connects three office locations:



\- Hyderabad – Head Office

\- Bengaluru – Branch Office

\- Chennai – Branch Office



Each branch has a router and a switch. The switches connect local devices, and the routers provide communication between different networks.



The network is divided into VLANs so that different departments can use separate logical networks.



\## 2. Basic Network Design



The network contains the following devices:



| Location | Router | Switch |

|---|---|---|

| Hyderabad | R1-HQ | SW1-HQ |

| Bengaluru | R2-BLR | SW2-BLR |

| Chennai | R3-CHN | SW3-CHN |



\### What does each device do?



\*\*Router\*\*



A router connects different IP networks. In this project, routers are used to connect the three branch networks.



\*\*Switch\*\*



A switch connects computers and other devices inside a local network.



\*\*VLAN\*\*



A VLAN (Virtual Local Area Network) divides a physical switch network into separate logical networks.



For example, Finance and HR can use separate VLANs even if their devices are connected to the same physical switch.



\## 3. VLAN and IP Addressing Plan



The following table shows the VLANs and IP networks used in the project.



| Location | VLAN ID | Department / Network | Network Address | Default Gateway |

|---|---:|---|---|---|

| Hyderabad | 10 | Finance | 192.168.10.0/24 | 192.168.10.1 |

| Hyderabad | 20 | HR | 192.168.11.0/24 | 192.168.11.1 |

| Bengaluru | 30 | IT | 192.168.20.0/24 | 192.168.20.1 |

| Bengaluru | 40 | Finance | 192.168.21.0/24 | 192.168.21.1 |

| Chennai | 50 | Network | 192.168.30.0/24 | 192.168.30.1 |

| Chennai | 60 | Operations | 192.168.31.0/24 | 192.168.31.1 |



\*\*Note:\*\* `/24` is the network prefix. It is equivalent to the subnet mask `255.255.255.0`.



\### What is a default gateway?



A default gateway is the router address that a computer uses when it needs to communicate with a device outside its own local network.



For example:



\- A Hyderabad Finance computer uses `192.168.10.1` as its gateway.

\- A Bengaluru IT computer uses `192.168.20.1` as its gateway.

\- A Chennai Operations computer uses `192.168.31.1` as its gateway.



\## 4. Router-to-Router Connections



The three routers are connected using point-to-point networks.



| Connection | Router Interface | IP Address |

|---|---|---|

| HQ to BLR | R1-HQ Gi0/1 | 10.0.12.1/30 |

| HQ to BLR | R2-BLR Gi0/1 | 10.0.12.2/30 |

| HQ to CHN | R1-HQ Gi0/0 | 10.0.13.1/30 |

| HQ to CHN | R3-CHN Gi0/0 | 10.0.13.2/30 |



\### What does /30 mean?



A `/30` network provides two usable IP addresses. This is useful for point-to-point router connections because only two router interfaces need addresses on each link.



The two router connections use:



\- `10.0.12.0/30` for the HQ–BLR connection.

\- `10.0.13.0/30` for the HQ–CHN connection.



\## 5. Inter-VLAN Routing



Devices in different VLANs belong to different IP networks.



To allow communication between VLANs, a router must provide routing.



This project uses router subinterfaces for VLAN routing.



For example, on R1-HQ:



\- `GigabitEthernet0/2.10` is associated with VLAN 10.

\- `GigabitEthernet0/2.20` is associated with VLAN 20.



The subinterfaces use 802.1Q VLAN tagging.



\### What is 802.1Q?



802.1Q is a standard used to identify VLAN traffic on trunk links.



The router uses the VLAN tag to identify which VLAN a frame belongs to.



\## 6. Trunk Links



A trunk link carries traffic for multiple VLANs over one physical connection.



This is useful when a switch needs to send traffic from different VLANs to a router.



In this project, trunking is part of the switch and router connectivity.



You can inspect the switch configuration files in the `Configurations` folder and the trunk verification screenshots in the `Screenshots` folder.



\## 7. Static Routing



Static routing is used to tell a router how to reach a remote network.



Unlike dynamic routing protocols, static routes are manually configured by the network administrator.



\### Static routes configured in this project



\*\*R1-HQ\*\*



The HQ router has routes to the Bengaluru and Chennai networks.



| Destination Network | Next Hop |

|---|---|

| 192.168.20.0/24 | 10.0.12.2 |

| 192.168.21.0/24 | 10.0.12.2 |

| 192.168.30.0/24 | 10.0.13.2 |

| 192.168.31.0/24 | 10.0.13.2 |



\*\*R2-BLR\*\*



The Bengaluru router has routes to the HQ and Chennai networks.



| Destination Network | Next Hop |

|---|---|

| 192.168.10.0/24 | 10.0.12.1 |

| 192.168.11.0/24 | 10.0.12.1 |

| 192.168.30.0/24 | 10.0.12.1 |

| 192.168.31.0/24 | 10.0.12.1 |



\*\*R3-CHN\*\*



The Chennai router has routes to the HQ and Bengaluru networks.



| Destination Network | Next Hop |

|---|---|

| 192.168.10.0/24 | 10.0.13.1 |

| 192.168.11.0/24 | 10.0.13.1 |

| 192.168.20.0/24 | 10.0.13.1 |

| 192.168.21.0/24 | 10.0.13.1 |



\### How does static routing work?



For example, when a device in the Hyderabad network sends traffic to the Bengaluru IT network:



1\. The computer sends traffic to its default gateway.

2\. The HQ router checks its routing table.

3\. It finds the route for `192.168.20.0/24`.

4\. It forwards the traffic to the next hop `10.0.12.2`.

5\. The Bengaluru router receives the traffic and routes it toward the destination network.



\## 8. How to Explore the Network



Open `Network-Topology/SecureBranch.pkt` in Cisco Packet Tracer.



You can inspect:



\- Router and switch connections.

\- VLAN configuration.

\- Router subinterfaces.

\- Trunk links.

\- Static routes.

\- ACL configuration.



Useful verification commands include:



```text

show ip interface brief

show ip route

show vlan brief

show interfaces trunk

```



Run each command on the appropriate router or switch.



\## 9. Learning Outcomes



After studying this architecture, beginners should understand:



\- The difference between routers and switches.

\- How VLANs separate networks.

\- How IP addresses and default gateways work.

\- Why trunk links are required.

\- How router subinterfaces support VLAN routing.

\- How static routes connect remote networks.



\## 10. Important Note



The routing tables describe the configured routes. Successful communication between two endpoints must still be verified through testing.



ACL rules can also block traffic even when a valid route exists.

