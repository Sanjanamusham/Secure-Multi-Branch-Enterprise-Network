<a id="top"></a>

<p align="center">
  <a href="Network-Topology/SecureBranch.pkt"><img src="https://img.shields.io/badge/Cisco-Packet%20Tracer-1BA0D7?style=for-the-badge&amp;logo=cisco&amp;logoColor=white" alt="Cisco Packet Tracer"></a>
  <a href="#wireshark"><img src="https://img.shields.io/badge/Wireshark-Traffic%20Analysis-1679A7?style=for-the-badge&amp;logo=wireshark&amp;logoColor=white" alt="Wireshark"></a>
  <a href="Python-Automation/"><img src="https://img.shields.io/badge/Python-Network%20Monitor-3776AB?style=for-the-badge&amp;logo=python&amp;logoColor=white" alt="Python"></a>
  <a href="#wireshark"><img src="https://img.shields.io/badge/Kali-Linux-557C94?style=for-the-badge&amp;logo=kalilinux&amp;logoColor=white" alt="Kali Linux"></a>
  <a href="#wireshark"><img src="https://img.shields.io/badge/VMware-Workstation-607078?style=for-the-badge&amp;logo=vmware&amp;logoColor=white" alt="VMware"></a>
</p>

<p align="center">
  <a href="#vlan-ip"><img src="https://img.shields.io/badge/VLANs-6-brightgreen?style=flat-square" alt="VLANs"></a>
  <a href="#routing"><img src="https://img.shields.io/badge/Routing-Static-blue?style=flat-square" alt="Static Routing"></a>
  <a href="#acl"><img src="https://img.shields.io/badge/Security-ACLs-red?style=flat-square" alt="ACL"></a>
  <a href="#ssh-port-security"><img src="https://img.shields.io/badge/Remote%20Access-SSHv2-orange?style=flat-square" alt="SSH"></a>
  <a href="#ssh-port-security"><img src="https://img.shields.io/badge/Switch-Port%20Security-purple?style=flat-square" alt="Port Security"></a>
  <a href="#testing"><img src="https://img.shields.io/badge/Status-Tested%20%E2%9C%85-success?style=flat-square" alt="Status"></a>
</p>

<p align="center">
  <a href="https://github.com/Sanjanamusham/Secure-Multi-Branch-Enterprise-Network"><img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub Repository"></a>
  <a href="Configurations/"><img src="https://img.shields.io/badge/Folder-Configurations-2ea44f?style=for-the-badge" alt="Configurations"></a>
  <a href="Screenshots/"><img src="https://img.shields.io/badge/Folder-Screenshots-0366d6?style=for-the-badge" alt="Screenshots"></a>
  <a href="Documentation/"><img src="https://img.shields.io/badge/Folder-Documentation-8957e5?style=for-the-badge" alt="Documentation"></a>
  <a href="#testing"><img src="https://img.shields.io/badge/Jump%20to-Test%20Results-success?style=for-the-badge" alt="Test Results"></a>
</p>

<h1 align="center">🛡️ SecureBranch — Secure Multi-Branch Network Lab</h1>

<p align="center"><b>A three-branch enterprise network built in Cisco Packet Tracer with VLANs, static routing, ACLs, SSH hardening, port security, Wireshark analysis and a Python uptime monitor.</b></p>

<p align="center">
  <a href="#overview">📖 Overview</a> •
  <a href="#architecture">🌐 Architecture</a> •
  <a href="#vlan-ip">🏷️ VLANs &amp; IPs</a> •
  <a href="#routing">🧭 Routing</a> •
  <a href="#acl">🚧 ACLs</a> •
  <a href="#ssh-port-security">🔐 SSH &amp; Port Security</a> •
  <a href="#wireshark">🦈 Wireshark</a> •
  <a href="#python-monitor">🐍 Python Monitor</a> •
  <a href="#testing">✅ Testing</a> •
  <a href="#screenshots-folders">📸 Screenshots &amp; Folders</a>
</p>

> 🔗 **Repository:** <https://github.com/Sanjanamusham/Secure-Multi-Branch-Enterprise-Network>

> 💡 **How to read this page:** screenshots are folded away so the page stays short. Click any **📸 Figure** title to open it — each one comes with a short explanation of what you are looking at.

---

<a id="overview"></a>
## 📖 1. Project Overview and Objectives

**SecureBranch** simulates a small company with **three offices** — a headquarters (HQ) and two branches, **Bengaluru (BLR)** and **Chennai (CHN)**. Each office has its own switch, its own router and two departments, and everything is joined together through the HQ router.

The goal is to show how a real network can be **built, protected and checked**, step by step, in a way that a beginner can follow.

### 🎯 Objectives

- [x] Build a **three-branch network** with one router and one switch per site
- [x] Split every site into **two VLANs** (one per department)
- [x] Let different sites talk to each other using **static routes**
- [x] Block unwanted traffic between departments using **Access Control Lists (ACLs)**
- [x] Secure remote login with **SSH version 2** (no Telnet)
- [x] Protect switch ports with **port security** (sticky MAC addresses)
- [x] Capture and read real traffic with **Wireshark**
- [x] Watch a server's availability with a **Python monitoring script**
- [x] **Test and prove** that everything works

### 🧒 Key terms for beginners

| Term | Simple explanation |
|---|---|
| **VLAN** | A "virtual" network inside a switch. It keeps departments separate even though they share the same hardware. |
| **Trunk** | A switch-to-router cable that carries traffic for several VLANs at once. |
| **Router-on-a-stick** | One router port split into sub-interfaces so a single cable can route between VLANs. |
| **Static route** | A path you type in by hand that tells a router "to reach network X, send traffic to router Y". |
| **ACL** | A list of permit/deny rules, like a security guard checking a visitor list. |
| **SSH** | An encrypted way to log in to a device remotely. |
| **Port security** | A switch feature that only lets known devices use a port. |
| **ICMP / ping** | The simple "are you there?" message used to test connectivity. |

<p align="right"><a href="#top">⬆ Back to top</a></p>

---

<a id="architecture"></a>
## 🌐 2. Three-Branch Network Architecture

The network is a **hub-and-spoke** design: HQ is the hub, and BLR and CHN each connect to HQ. BLR and CHN do **not** have a direct link — their traffic goes through HQ.

```mermaid
graph TD
    R2["R2-BLR<br/>Bengaluru branch"] ---|"10.0.12.0/30"| R1["R1-HQ<br/>Headquarters"]
    R1 ---|"10.0.13.0/30"| R3["R3-CHN<br/>Chennai branch"]
    R1 --- SW1["SW1-HQ"]
    R2 --- SW2["SW2-BLR"]
    R3 --- SW3["SW3-CHN"]
    SW1 --- HR["PC-HQ-HR"]
    SW1 --- FIN["PC-HQ-FIN"]
    SW1 --- SRV["SRV-HQ"]
    SW2 --- IT["PC-BLR-IT"]
    SW2 --- SALES["PC-BLR-SALES"]
    SW3 --- OPS["PC-CHN-OPS"]
    SW3 --- MKT["PC-CHN-MKT"]
```

<details>
<summary><b>📸 Figure 1 – The complete network in Cisco Packet Tracer</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** The whole SecureBranch lab: three routers in a row (R2-BLR on the left, **R1-HQ in the middle**, R3-CHN on the right). Each router connects to its own switch, and each switch connects to two PCs. HQ also has a server (SRV-HQ).

**🧠 How to read it:**

- The dashed line across the top is the link between the routers.
- Follow one branch from top to bottom: **router → switch → PCs**.
- R1-HQ sits in the middle because it is the hub — BLR and CHN reach each other through it.

<p align="center">
  <img src="Screenshots/01-SecureBranch-Network-Topology.png" alt="SecureBranch network topology in Cisco Packet Tracer" width="900">
</p>

</details>

### 🖥️ Devices

| Site | Router | Switch | Hosts |
|---|---|---|---|
| 🏢 **HQ** | R1-HQ (Cisco 2911) | SW1-HQ (Cisco 2960) | PC-HQ-HR, PC-HQ-FIN, SRV-HQ |
| 🏙️ **BLR** | R2-BLR (Cisco 2911) | SW2-BLR (Cisco 2960) | PC-BLR-IT, PC-BLR-SALES |
| 🏭 **CHN** | R3-CHN (Cisco 2911) | SW3-CHN (Cisco 2960) | PC-CHN-OPS, PC-CHN-MKT |

### 🔌 Router-to-router links

| Link | Subnet | R1-HQ side | Branch side |
|---|---|---|---|
| HQ ↔ BLR | `10.0.12.0/30` | Gi0/1 – `10.0.12.1` | R2-BLR Gi0/1 – `10.0.12.2` |
| HQ ↔ CHN | `10.0.13.0/30` | Gi0/0 – `10.0.13.1` | R3-CHN Gi0/0 – `10.0.13.2` |

> 💡 A `/30` network has only two usable addresses, which makes it perfect for a link between exactly two routers.

<p align="right"><a href="#top">⬆ Back to top</a></p>

---

<a id="vlan-ip"></a>
## 🏷️ 3. VLAN and IP Addressing Details

Every site has **two VLANs**. The switch puts each PC in its VLAN, the switch's `Gi0/1` port is a **trunk** to the router, and the router has one **sub-interface per VLAN** that acts as the default gateway.

### 📋 VLAN plan

| Site | VLAN | Name | Network | Gateway (router sub-interface) | Switch port |
|---|---|---|---|---|---|
| 🏢 HQ | 10 | HR | `192.168.10.0/24` | `192.168.10.1` (R1 Gi0/2.10) | Fa0/1 |
| 🏢 HQ | 20 | FINANCE | `192.168.11.0/24` | `192.168.11.1` (R1 Gi0/2.20) | Fa0/2 |
| 🏙️ BLR | 30 | IT | `192.168.20.0/24` | `192.168.20.1` (R2 Gi0/0.30) | Fa0/1 |
| 🏙️ BLR | 40 | SALES | `192.168.21.0/24` | `192.168.21.1` (R2 Gi0/0.40) | Fa0/2 |
| 🏭 CHN | 50 | OPERATIONS | `192.168.30.0/24` | `192.168.30.1` (R3 Gi0/1.50) | Fa0/1 |
| 🏭 CHN | 60 | MARKETING | `192.168.31.0/24` | `192.168.31.1` (R3 Gi0/1.60) | Fa0/2 |

### 🛠️ Switch management addresses

| Switch | Management interface | IP address | Default gateway |
|---|---|---|---|
| SW1-HQ | `Vlan10` | `192.168.10.2/24` | `192.168.10.1` |
| SW2-BLR | `Vlan30` | `192.168.20.2/24` | `192.168.20.1` |
| SW3-CHN | `Vlan50` | `192.168.30.2/24` | `192.168.30.1` |

<details>
<summary><b>📸 Figure 2 – VLANs on SW1-HQ (`show vlan brief`)</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** The command `show vlan brief` lists every VLAN on the HQ switch and which ports belong to it.

**🧠 How to read it:**

- **VLAN 10 – HR** is on port `Fa0/1`; **VLAN 20 – FINANCE** is on port `Fa0/2`.
- **VLAN 1 (default)** holds all the unused ports (`Fa0/3` – `Fa0/24`, `Gig0/2`).
- VLANs 1002–1005 are old built-in VLANs that every Cisco switch has — you can ignore them.
- `Gig0/1` is not listed because it is the trunk port to the router.

<p align="center">
  <img src="Screenshots/02-HQ-VLAN-Configuration.png" alt="show vlan brief on SW1-HQ" width="800">
</p>

</details>

<details>
<summary><b>📸 Figure 3 – Trunk link on SW1-HQ (`show interfaces trunk`)</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** Shows the single cable between the switch and the router, which carries several VLANs at once.

**🧠 How to read it:**

- `Gig0/1` – **trunking** with **802.1q** (the standard way to tag VLAN traffic).
- **Native vlan 1** is the VLAN used for untagged traffic.
- The last lines list the VLANs passing through the trunk: **1, 10 and 20**.

<p align="center">
  <img src="Screenshots/05-Switch-Trunk-Configuration-SW1-HQ.png" alt="show interfaces trunk on SW1-HQ" width="800">
</p>

</details>

🔎 More evidence: [BLR VLANs](Screenshots/03-BLR-VLAN-Configuration.png) • [CHN VLANs](Screenshots/04-CHN-VLAN-Configuration.png) • [SW2 trunk](Screenshots/05-Switch-Trunk-Configuration-SW2-BLR.png) • [SW3 trunk](Screenshots/05-Switch-Trunk-Configuration-SW3-CHN.png) • [R1 interfaces](Screenshots/07-Router-Interface-Configuration-R1-HQ.png) • [R2 interfaces](Screenshots/07-Router-Interface-Configuration-R2-BLR.png) • [R3 interfaces](Screenshots/07-Router-Interface-Configuration-R3-CHN.png)

<p align="right"><a href="#top">⬆ Back to top</a></p>

---

<a id="routing"></a>
## 🧭 4. Static Routing

A router automatically knows only the networks that are **directly attached** to it. To reach the other sites, each router needs **static routes** that say *"to reach this network, send the packet to that next hop."*

### R1-HQ (the hub)

| Destination | Next hop | Reaches |
|---|---|---|
| `192.168.20.0/24` | `10.0.12.2` | BLR – IT |
| `192.168.21.0/24` | `10.0.12.2` | BLR – SALES |
| `192.168.30.0/24` | `10.0.13.2` | CHN – OPERATIONS |
| `192.168.31.0/24` | `10.0.13.2` | CHN – MARKETING |

### R2-BLR and R3-CHN (the spokes)

Each branch sends everything for the other sites to **R1-HQ**.

| Router | Destinations | Next hop |
|---|---|---|
| R2-BLR | `192.168.10.0`, `192.168.11.0`, `192.168.30.0`, `192.168.31.0` (all `/24`) | `10.0.12.1` |
| R3-CHN | `192.168.10.0`, `192.168.11.0`, `192.168.20.0`, `192.168.21.0` (all `/24`) | `10.0.13.1` |

```text
! Example from R1-HQ
ip route 192.168.20.0 255.255.255.0 10.0.12.2
ip route 192.168.30.0 255.255.255.0 10.0.13.2
```

<details>
<summary><b>📸 Figure 4 – Routing table of R1-HQ (`show ip route`)</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** The routing table is the router's "map". It lists every network the router knows how to reach.

**🧠 How to read it:**

- **C** = directly connected network, **L** = the router's own address on that network.
- **S** = a **static route** that you typed in. R1 has four of them, pointing to the BLR and CHN networks.
- `via 10.0.12.2` / `via 10.0.13.2` is the **next hop** — the neighbouring router that will carry the packet onwards.
- `[1/0]` is just the route's priority and cost; you can ignore it as a beginner.

<p align="center">
  <img src="Screenshots/08-Static-Routing-Verification-R1-HQ.png" alt="show ip route on R1-HQ" width="800">
</p>

</details>

🔎 Also see: [R2-BLR routing table](Screenshots/08-Static-Routing-Verification-R2-BLR.png) • [R3-CHN routing table](Screenshots/08-Static-Routing-Verification-R3-CHN.png)

<p align="right"><a href="#top">⬆ Back to top</a></p>

---

<a id="acl"></a>
## 🚧 5. ACL Security Rules

An **Access Control List (ACL)** filters traffic. Each site has one ACL that stops the **first department** from reaching the **second department** in the same office.

| Site | ACL name | Applied on | Direction | Blocks traffic from → to |
|---|---|---|---|---|
| 🏢 HQ | `HQ-HR-RESTRICTION` | R1 `Gi0/2.10` | in | HR `192.168.10.0/24` → FINANCE `192.168.11.0/24` |
| 🏙️ BLR | `BLR-IT-RESTRICTION` | R2 `Gi0/0.30` | in | IT `192.168.20.0/24` → SALES `192.168.21.0/24` |
| 🏭 CHN | `CHN-OPS-RESTRICTION` | R3 `Gi0/1.50` | in | OPERATIONS `192.168.30.0/24` → MARKETING `192.168.31.0/24` |

### 📜 The HQ rule set

```text
ip access-list extended HQ-HR-RESTRICTION
 permit icmp 192.168.10.0 0.0.0.255 192.168.11.0 0.0.0.255 echo-reply
 deny   ip   192.168.10.0 0.0.0.255 192.168.11.0 0.0.0.255
 permit ip   any any

interface GigabitEthernet0/2.10
 ip access-group HQ-HR-RESTRICTION in
```

### 🧠 How to read it

1. The router checks the rules **from top to bottom** and uses the **first match**.
2. **Line 1** lets HR send ping *replies* to Finance — so Finance can still ping HR and get an answer.
3. **Line 2** blocks every other kind of traffic from HR to Finance.
4. **Line 3** allows all other traffic, so nothing else in the network is affected.
5. `0.0.0.255` is a **wildcard mask**: it means "match any host in this /24 network".

<details>
<summary><b>📸 Figure 5 – ACL on R1-HQ (`show access-lists`)</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** Shows the HQ access list after the echo-reply rule was added at the top, and how many packets each rule has matched.

**🧠 How to read it:**

- The numbers `5`, `10`, `20` are rule numbers — the router checks the **lowest number first**.
- Rule `5` permits ping **replies** from HR to Finance (4 matches).
- Rule `10` **denies** all other HR → Finance traffic (24 matches — this is the blocking).
- Rule `20` permits everything else (12 matches).
- The `(… match(es))` counter is how you prove that an ACL is really being used.

<p align="center">
  <img src="Screenshots/10-HQ-ACL-Verification.png" alt="HQ ACL verification on R1-HQ" width="800">
</p>

</details>

🔎 Also see: [BLR ACL](Screenshots/11-BLR-ACL-Verification.png) • [CHN ACL](Screenshots/12-CHN-ACL-Verification.png)

> 📝 **Note:** `BLR-IT-RESTRICTION` currently has only a deny and a permit-any line (no echo-reply exception like HQ and CHN). That means a ping from BLR-SALES to BLR-IT will not get its reply back. Add the same `permit icmp ... echo-reply` line if you want all three sites to behave the same way.

<p align="right"><a href="#top">⬆ Back to top</a></p>

---

<a id="ssh-port-security"></a>
## 🔐 6. SSH and Switch Port Security

### 🔑 SSH (secure remote login)

All three routers and all three switches are set up so that remote login is **encrypted (SSHv2) and password-protected**. Telnet is turned off.

```text
ip ssh version 2
ip domain-name securebranch.local
username netadmin privilege 15 secret 5 <passwd>

line vty 0 4
 login local
 transport input ssh
```

| Setting | Why it matters |
|---|---|
| `ip ssh version 2` | Uses the stronger SSH version |
| `login local` | Users must log in with the local `netadmin` account |
| `transport input ssh` | Only SSH is allowed — Telnet is blocked |
| `secret 5 <passwd>` | The password is stored as a hash, not plain text *(hidden here on purpose)* |

<details>
<summary><b>📸 Figure 6 – SSH status on R1-HQ (`show ip ssh`)</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** Confirms that secure remote login is switched on.

**🧠 How to read it:**

- **SSH Enabled – version 2.0** means the strong version of SSH is active.
- The router waits **120 seconds** for a login and allows **3 attempts**.
- The same result was captured on R2-BLR and R3-CHN (see the links below).

<p align="center">
  <img src="Screenshots/09-SSH-Security-Verification-R1-HQ.png" alt="show ip ssh on R1-HQ" width="800">
</p>

</details>

🔎 Also see: [R2 SSH](Screenshots/09-SSH-Security-Verification-R2-BLR.png) • [R3 SSH](Screenshots/09-SSH-Security-Verification-R3-CHN.png)

### 🔒 Switch port security

On every switch, the two PC ports (`Fa0/1` and `Fa0/2`) learn the first PC's MAC address and then **only allow that PC**.

```text
interface FastEthernet0/1
 switchport mode access
 switchport access vlan 10
 switchport port-security
 switchport port-security mac-address sticky
 switchport port-security violation restrict
```

| Option | Meaning |
|---|---|
| `mac-address sticky` | The switch remembers the connected PC's MAC address automatically |
| maximum = 1 | Only one device may use the port |
| `violation restrict` | If an unknown device connects, its traffic is dropped and the event is counted — the port stays up |

<details>
<summary><b>📸 Figure 7 – Port security on SW1-HQ (`show port-security`)</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** The top table gives a summary for the protected ports; the lower output gives the details for `Fa0/1`.

**🧠 How to read it:**

- **MaxSecureAddr 1 / CurrentAddr 1** – one device is allowed and one has been learned.
- **Violation count 0** – no unknown device has tried to connect.
- **Restrict** – the action taken if an unknown device does connect.
- **Secure-up** – the port is protected and working.
- **Sticky MAC Addresses: 1** – the switch remembered the PC's address automatically.

<p align="center">
  <img src="Screenshots/06-Switch-Port-Security-SW1-HQ.png" alt="show port-security on SW1-HQ" width="800">
</p>

</details>

🔎 Also see: [SW2 port security](Screenshots/06-Switch-Port-Security-SW2-BLR.png) • [SW3 port security](Screenshots/06-Switch-Port-Security-SW3-CHN.png)

<p align="right"><a href="#top">⬆ Back to top</a></p>

---

<a id="wireshark"></a>
## 🦈 7. Wireshark Traffic Analysis

**Wireshark** is a tool that records network packets so you can see exactly what is travelling on the wire. A **Kali Linux** virtual machine (VMware Workstation) was used to capture ping (ICMP) traffic in `SecureBranch-Kali-Traffic.pcapng`.

<details>
<summary><b>📸 Figure 8 – Wireshark ICMP capture on Kali Linux</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** Wireshark running inside the Kali VM with the filter `icmp`, so only ping packets are listed.

**🧠 How to read it:**

- Each **Echo (ping) request** from `192.168.240.129` is followed by an **Echo (ping) reply** from `192.168.240.2`.
- `seq=1 … seq=4` – four pings, numbered in order.
- `ttl=64` on requests and `ttl=128` on replies – the two systems use different defaults.
- The status bar at the bottom: **23 packets captured, 8 displayed, 0 dropped**.
- The highlighted row (frame 15) is opened in the lower panel to show its Ethernet, IP and ICMP layers.

<p align="center">
  <img src="Screenshots/15-Wireshark-Traffic-Capture.png" alt="Wireshark ICMP capture" width="900">
</p>

</details>

### 🔍 What the capture shows

| Item | Value |
|---|---|
| Capture file | `SecureBranch-Kali-Traffic.pcapng` (captured on the Kali VM) |
| Display filter | `icmp` |
| Packets captured / shown | 23 total, **8 displayed (34.8 %)** |
| Source (Kali VM) | `192.168.240.129` |
| Destination | `192.168.240.2` |
| Pattern | 4 × Echo **request** followed by 4 × Echo **reply** (seq = 1 to 4) |
| Packet size | 98 bytes on the wire |
| Timing | About one packet pair per second |
| TTL | Requests `64`, replies `128` |

### 🧒 Simple explanation

- Kali sends an **Echo request** ("are you there?") and the other side answers with an **Echo reply** ("yes!").
- Every request and its reply share the same **id** and **sequence number**, which is how Wireshark pairs them (`reply in …` / `request in …`).
- The **TTL** values differ because different operating systems start with different numbers (Linux 64, Windows 128).
- Dropped packets: **0 (0.0 %)** — nothing was lost.

> ℹ️ The Kali VM uses VMware's own virtual network (`192.168.240.x` addresses), which is separate from the Packet Tracer addresses above.

<p align="right"><a href="#top">⬆ Back to top</a></p>

---

<a id="python-monitor"></a>
## 🐍 8. Python Network Monitoring

A small Python script checks whether the **Kali server (`192.168.240.129`, port `5000`)** is reachable and writes one log line for every check, so you can see *when* it went down and *when* it came back.

📂 **Files:** script → [`Python-Automation/network_monitor.py`](Python-Automation/network_monitor.py) • live log → [`logs/monitor.log`](logs/monitor.log) • saved results → [`Test_results/Python-Monitor-Results.log`](Test_results/Python-Monitor-Results.log)

### 📝 Log format

```text
2026-12-05 20:24:44 | Kali Server | 192.168.240.129:5000 | ONLINE
```

| Part | Meaning |
|---|---|
| `2026-12-05 20:24:44` | Date and time of the check |
| `Kali Server` | Friendly name of the monitored device |
| `192.168.240.129:5000` | Address and port that was checked |
| `ONLINE` / `OFFLINE` | Result of the check |

### 🟢 State 1 – Everything online
The server answered on every check from **20:24:44 to 20:26:14**.

<details>
<summary><b>📸 Figure 11 – Monitor log – server online</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** Every line says **ONLINE**: the server answered on every check.

**🧠 How to read it:**

- A new line appears roughly every **5 seconds**.
- The columns are: time, device name, address:port, result.

<p align="center">
  <img src="Screenshots/16-Python-Monitor-Online.png" alt="Python monitor – server online" width="700">
</p>

</details>

### 🔴 State 2 – Server goes offline
The first `OFFLINE` result is logged at **20:27:07**, followed by two more at 20:27:14 and 20:27:21.

<details>
<summary><b>📸 Figure 12 – Monitor log – server goes offline</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** The last ONLINE line followed by the first three **OFFLINE** lines.

**🧠 How to read it:**

- OFFLINE means the check could not reach `192.168.240.129:5000`.
- This is how the monitor tells you *when* a problem started.

<p align="center">
  <img src="Screenshots/17-Python-Monitor-Offline.png" alt="Python monitor – server offline" width="700">
</p>

</details>

### 🟢 State 3 – Recovery
At **20:27:57** the monitor sees the server again and goes back to `ONLINE`.

<details>
<summary><b>📸 Figure 13 – Monitor log – server recovered</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** The last OFFLINE line followed by **ONLINE** again.

**🧠 How to read it:**

- The first ONLINE line after the outage marks the recovery.
- Together, screenshots 11–13 show the full story: up → down → up.

<p align="center">
  <img src="Screenshots/18-Python-Monitor-Recovery.png" alt="Python monitor – server recovered" width="700">
</p>

</details>

<p align="right"><a href="#top">⬆ Back to top</a></p>

---

<a id="testing"></a>
## ✅ 9. Testing Results

### 📊 Summary

| # | Test | What was checked | Result |
|---|---|---|---|
| 1 | **VLANs** | `show vlan brief` on all 3 switches | ✅ Correct VLANs and ports ([HQ](Screenshots/02-HQ-VLAN-Configuration.png), [BLR](Screenshots/03-BLR-VLAN-Configuration.png), [CHN](Screenshots/04-CHN-VLAN-Configuration.png)) |
| 2 | **Trunks** | `show interfaces trunk` | ✅ Gi0/1 trunking (802.1q) on all switches |
| 3 | **Interfaces** | `show ip interface brief` on all routers | ✅ All used interfaces `up/up` |
| 4 | **Static routing** | `show ip route` | ✅ Static (`S`) routes present on R1, R2 and R3 |
| 5 | **SSH** | `show ip ssh` | ✅ SSH enabled, version 2.0 on all routers |
| 6 | **Port security** | `show port-security` | ✅ Restrict mode, 1 sticky MAC, 0 violations |
| 7 | **ACLs** | `show access-lists` counters | ✅ Deny and permit counters increase when tested |
| 8 | **Allowed ping** | Finance → HR | ✅ Replies received |
| 9 | **Blocked ping** | HR → Finance | ✅ Blocked by the ACL |
| 10 | **Wireshark** | ICMP capture | ✅ Requests and replies matched, 0 dropped |
| 11 | **Python monitor** | Online → offline → online | ✅ Outage and recovery both logged |

### ✔️ Allowed ping — Finance → HR

`PC-HQ-FIN` pings `192.168.10.10` (PC-HQ-HR). The first attempt loses one packet because the PC is still learning the address (ARP); the second attempt is **4 out of 4 replies, 0 % loss**. `TTL=127` means the packet crossed exactly **one router**.

<details>
<summary><b>📸 Figure 9 – Allowed ping: Finance → HR</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** `PC-HQ-FIN` pings `PC-HQ-HR` (`192.168.10.10`). This direction is **allowed**.

**🧠 How to read it:**

- Run 1: one *Request timed out* (the PC was still learning the address with ARP), then 3 replies.
- Run 2: **4 out of 4 replies, 0 % loss**.
- `TTL=127` means the packet crossed **one router** (128 − 1).
- It works because HR's replies match the `echo-reply` permit rule.

<p align="center">
  <img src="Screenshots/13-Allowed-Ping-Test.png" alt="Allowed ping from PC-HQ-FIN to PC-HQ-HR" width="800">
</p>

</details>

### ⛔ Blocked ping — HR → Finance

`PC-HQ-HR` pings `192.168.11.10` (PC-HQ-FIN). The gateway `192.168.10.1` (R1) answers **"Destination host unreachable"** and every packet is lost — **100 % loss**. This is the `HQ-HR-RESTRICTION` ACL doing its job.

<details>
<summary><b>📸 Figure 10 – Blocked ping: HR → Finance</b> &nbsp;<i>(click to open)</i></summary>

**🔎 What you are looking at:** `PC-HQ-HR` pings `PC-HQ-FIN` (`192.168.11.10`). This direction is **blocked** on purpose.

**🧠 How to read it:**

- **Reply from 192.168.10.1: Destination host unreachable** – the HQ router is telling HR "you may not go there".
- **4 sent, 0 received, 100 % loss.**
- This is the `HQ-HR-RESTRICTION` ACL doing exactly what it was built to do.

<p align="center">
  <img src="Screenshots/14-Blocked-Ping-Test.png" alt="Blocked ping from PC-HQ-HR to PC-HQ-FIN" width="800">
</p>

</details>

### 🔧 Ideas for improvement

- Add an `enable secret` on every device (none is set right now).
- Shut down unused switch ports (`Fa0/3`–`Fa0/24`) and move them out of VLAN 1.
- Give `BLR-IT-RESTRICTION` the same echo-reply exception as HQ and CHN.
- Add a backup link between BLR and CHN so they don't depend only on HQ.

<p align="right"><a href="#top">⬆ Back to top</a></p>

---

<a id="screenshots-folders"></a>
## 📸 10. Screenshots and Project Folder Structure

### 🖼️ Screenshot index

| # | Screenshot | Shows |
|---|---|---|
| 01 | [Network topology](Screenshots/01-SecureBranch-Network-Topology.png) | Full Packet Tracer topology |
| 02 | [HQ VLANs](Screenshots/02-HQ-VLAN-Configuration.png) | `show vlan brief` – SW1-HQ |
| 03 | [BLR VLANs](Screenshots/03-BLR-VLAN-Configuration.png) | `show vlan brief` – SW2-BLR |
| 04 | [CHN VLANs](Screenshots/04-CHN-VLAN-Configuration.png) | `show vlan brief` – SW3-CHN |
| 05 | Trunks: [SW1](Screenshots/05-Switch-Trunk-Configuration-SW1-HQ.png) • [SW2](Screenshots/05-Switch-Trunk-Configuration-SW2-BLR.png) • [SW3](Screenshots/05-Switch-Trunk-Configuration-SW3-CHN.png) | `show interfaces trunk` |
| 06 | Port security: [SW1](Screenshots/06-Switch-Port-Security-SW1-HQ.png) • [SW2](Screenshots/06-Switch-Port-Security-SW2-BLR.png) • [SW3](Screenshots/06-Switch-Port-Security-SW3-CHN.png) | `show port-security` |
| 07 | Router interfaces: [R1](Screenshots/07-Router-Interface-Configuration-R1-HQ.png) • [R2](Screenshots/07-Router-Interface-Configuration-R2-BLR.png) • [R3](Screenshots/07-Router-Interface-Configuration-R3-CHN.png) | `show ip interface brief` |
| 08 | Static routes: [R1](Screenshots/08-Static-Routing-Verification-R1-HQ.png) • [R2](Screenshots/08-Static-Routing-Verification-R2-BLR.png) • [R3](Screenshots/08-Static-Routing-Verification-R3-CHN.png) | `show ip route` |
| 09 | SSH: [R1](Screenshots/09-SSH-Security-Verification-R1-HQ.png) • [R2](Screenshots/09-SSH-Security-Verification-R2-BLR.png) • [R3](Screenshots/09-SSH-Security-Verification-R3-CHN.png) | `show ip ssh` |
| 10 | [HQ ACL](Screenshots/10-HQ-ACL-Verification.png) | `show access-lists` – R1-HQ |
| 11 | [BLR ACL](Screenshots/11-BLR-ACL-Verification.png) | `show access-lists` – R2-BLR |
| 12 | [CHN ACL](Screenshots/12-CHN-ACL-Verification.png) | `show access-lists` – R3-CHN |
| 13 | [Allowed ping](Screenshots/13-Allowed-Ping-Test.png) | Finance → HR succeeds |
| 14 | [Blocked ping](Screenshots/14-Blocked-Ping-Test.png) | HR → Finance blocked |
| 15 | [Wireshark capture](Screenshots/15-Wireshark-Traffic-Capture.png) | ICMP requests and replies |
| 16 | [Monitor – online](Screenshots/16-Python-Monitor-Online.png) | Server reachable |
| 17 | [Monitor – offline](Screenshots/17-Python-Monitor-Offline.png) | Outage detected |
| 18 | [Monitor – recovery](Screenshots/18-Python-Monitor-Recovery.png) | Server back online |

### 📁 Project folder structure

```text
SecureBranch/
├── .gitignore
├── README.md                          ← you are here
├── Configurations/                    ← running-configs of all devices
│   ├── R1-HQ.txt
│   ├── R2-BLR.txt
│   ├── R3-CHN.txt
│   ├── SW1-HQ.txt
│   ├── SW2-BLR.txt
│   └── SW3-CHN.txt
├── Documentation/                     ← extra written notes
│   ├── Network-Architecture.md
│   ├── Project-Overview.md
│   └── Security-Implementation.md
├── logs/
│   └── monitor.log                    ← log written by the Python monitor
├── Network-Topology/
│   └── SecureBranch.pkt               ← Cisco Packet Tracer project file
├── Python-Automation/
│   └── network_monitor.py             ← the monitoring script
├── Screenshots/                       ← proof screenshots (01 – 18 + 2 extras)
├── Security/
│   ├── ACL-Testing-Results.md
│   └── Security-Policies.md
└── Test_results/
    └── Python-Monitor-Results.log     ← saved monitor results
```

### 📂 Quick links

| Folder | What you will find | Open |
|---|---|---|
| ⚙️ Configurations | Router and switch configs (password hidden as `<passwd>`) | [Configurations/](Configurations/) |
| 🗺️ Network-Topology | The Packet Tracer file | [SecureBranch.pkt](Network-Topology/SecureBranch.pkt) |
| 📚 Documentation | Overview, architecture and security notes | [Documentation/](Documentation/) |
| 🛡️ Security | ACL test results and security policies | [Security/](Security/) |
| 🐍 Python-Automation | The network monitor script | [Python-Automation/](Python-Automation/) |
| 📝 logs / Test_results | Monitor log and saved results | [logs/](logs/) • [Test_results/](Test_results/) |
| 📸 Screenshots | All proof images | [Screenshots/](Screenshots/) |

### ⚙️ Configuration files

| Device | File |
|---|---|
| R1-HQ | [`Configurations/R1-HQ.txt`](Configurations/R1-HQ.txt) |
| R2-BLR | [`Configurations/R2-BLR.txt`](Configurations/R2-BLR.txt) |
| R3-CHN | [`Configurations/R3-CHN.txt`](Configurations/R3-CHN.txt) |
| SW1-HQ | [`Configurations/SW1-HQ.txt`](Configurations/SW1-HQ.txt) |
| SW2-BLR | [`Configurations/SW2-BLR.txt`](Configurations/SW2-BLR.txt) |
| SW3-CHN | [`Configurations/SW3-CHN.txt`](Configurations/SW3-CHN.txt) |

### ▶️ Try it yourself

1. Download the project: `git clone https://github.com/Sanjanamusham/Secure-Multi-Branch-Enterprise-Network.git`
2. Open `Network-Topology/SecureBranch.pkt` in **Cisco Packet Tracer**.
3. Click a device → **CLI** tab, then compare it with its file in [`Configurations/`](Configurations/).
4. If you rebuild a device from a config file, replace `<passwd>` with your own password, e.g. `username netadmin privilege 15 secret YourPassword`.
5. SSH also needs encryption keys: run `crypto key generate rsa` on the device after setting the domain name.
6. From a PC, run the [allowed and blocked ping tests](#testing) to see the ACLs in action.

---

<p align="center"><b>🛡️ SecureBranch</b> — built for learning networking, security and monitoring, one step at a time.</p>

<p align="center">
  <img src="https://img.shields.io/badge/Made%20with-Packet%20Tracer-1BA0D7?style=flat-square&amp;logo=cisco&amp;logoColor=white" alt="Made with Packet Tracer">
  <img src="https://img.shields.io/badge/Type-Learning%20Project-brightgreen?style=flat-square" alt="Learning Project">
</p>

<p align="center"><a href="#overview">⬆ Back to top</a> • <a href="https://github.com/Sanjanamusham/Secure-Multi-Branch-Enterprise-Network">🔗 Repository</a></p>
