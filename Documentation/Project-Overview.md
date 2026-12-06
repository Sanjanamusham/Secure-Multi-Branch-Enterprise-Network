# SecureBranch – Multi-Branch Network Security Project

## 1. Introduction

SecureBranch is a hands-on networking project that demonstrates how to build and secure a small business network connecting three different branch offices.

The project uses Cisco Packet Tracer to create a network for the following locations:

- Hyderabad – Head Office (HQ)
- Bengaluru – Branch Office
- Chennai – Branch Office

Each location has its own local network. Routers connect the branches, while switches connect computers and other devices within each branch.

The main goal is to understand how a multi-branch network works and how basic network security can be applied.

## 2. Project Objectives

The main objectives of this project are:

- Build a network connecting three branch offices.
- Divide networks into separate VLANs.
- Configure routers and switches.
- Configure trunk links to carry traffic for multiple VLANs.
- Configure static routing between branch networks.
- Secure switch access ports using port security.
- Enable secure remote device management using SSH.
- Apply Access Control Lists (ACLs) to control network traffic.
- Test allowed and blocked communication.
- Capture network traffic using Wireshark.
- Create a simple Python script to monitor network service availability.

## 3. Technologies and Tools Used

| Tool / Technology | Purpose |
|---|---|
| Cisco Packet Tracer | Network design and simulation |
| Cisco Routers | Connect different branch networks |
| Cisco Switches | Connect devices within local networks |
| VLANs | Separate devices into logical networks |
| Static Routing | Allow communication between remote networks |
| ACLs | Control which network traffic is allowed or denied |
| SSH | Secure remote management of network devices |
| Port Security | Restrict unauthorized devices on switch access ports |
| Wireshark | Capture and inspect network traffic |
| Kali Linux | Provide the environment used for traffic capture and monitoring tests |
| Python | Automate basic network service availability checks |

## 4. Network Locations

The project contains three locations:

### Hyderabad – Head Office

The Hyderabad office acts as the head office.

- Router: R1-HQ
- Switch: SW1-HQ
- Finance network: 192.168.10.0/24
- HR network: 192.168.11.0/24

### Bengaluru – Branch Office

The Bengaluru office has separate networks for its departments.

- Router: R2-BLR
- Switch: SW2-BLR
- IT network: 192.168.20.0/24
- Finance network: 192.168.21.0/24

### Chennai – Branch Office

The Chennai office also uses separate networks.

- Router: R3-CHN
- Switch: SW3-CHN
- Network: 192.168.30.0/24
- Operations network: 192.168.31.0/24

## 5. Security Features Implemented

The following security features are included:

1. **VLAN Segmentation:** Separates departments into different logical networks.
2. **Switch Port Security:** Helps control which devices can connect through selected switch access ports.
3. **SSH:** Provides secure remote access to routers.
4. **Access Control Lists:** Controls traffic between selected networks.
5. **Traffic Inspection:** Wireshark is used to observe captured network traffic.

## 6. Network Monitoring

A small Python monitoring script is included in the project.

The script checks the availability of an HTTP service hosted on the Kali Linux virtual machine.

It records three important conditions:

- ONLINE – The service is reachable.
- OFFLINE – The service is not reachable.
- RECOVERY – The service becomes reachable again after being unavailable.

The monitoring output is saved in the `logs` and `Test_results` folders.

This demonstrates a basic example of using Python to automate a network availability check.

## 7. Project Folder Structure

```text
SecureBranch/
│
├── Configurations/
│   ├── R1-HQ.txt
│   ├── R2-BLR.txt
│   ├── R3-CHN.txt
│   ├── SW1-HQ.txt
│   ├── SW2-BLR.txt
│   └── SW3-CHN.txt
│
├── Documentation/
│   ├── Project-Overview.md
│   ├── Network-Architecture.md
│   └── Security-Implementation.md
│
├── logs/
│   └── monitor.log
│
├── Network-Topology/
│   └── SecureBranch.pkt
│
├── Python-Automation/
│   └── network_monitor.py
│
├── Screenshots/
│   └── Project screenshots and verification evidence
│
├── Security/
│   ├── Security-Policies.md
│   └── ACL-Testing-Results.md
│
├── Test_results/
│   └── Python-Monitor-Results.log
│
└── README.md
```

## 8. How to Explore This Project

Beginners can follow this order:

1. Read the main `README.md` file.
2. Open `Network-Topology/SecureBranch.pkt` using Cisco Packet Tracer.
3. Read `Network-Architecture.md` to understand the network design.
4. Explore the router and switch configuration files in the `Configurations` folder.
5. Read `Security-Implementation.md` to understand the security features.
6. Read the documents in the `Security` folder to understand the security policies and ACL testing.
7. Explore the screenshots to see the configuration and verification results.
8. Open `Python-Automation/network_monitor.py` to understand the monitoring script.

## 9. Learning Outcomes

By exploring and practising this project, beginners can learn:

- How a multi-branch network is designed.
- How VLANs separate departments.
- How routers connect different IP networks.
- How static routes are used to reach remote networks.
- How switch port security helps protect access ports.
- How SSH is used for secure device management.
- How ACLs control network traffic.
- How to verify network connectivity.
- How Wireshark helps inspect network traffic.
- How Python can be used for basic network monitoring.

## 10. Important Note

This is a learning and simulation project created using Cisco Packet Tracer and supporting tools.

The configurations and test results demonstrate the features implemented in this project. They should not be considered a complete production-ready enterprise security design.
