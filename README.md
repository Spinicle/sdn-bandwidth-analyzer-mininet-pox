# SDN Bandwidth Measurement using Mininet and POX

## 📌 Overview

This project demonstrates Software Defined Networking (SDN) using Mininet and a custom POX controller. It implements a learning switch using OpenFlow rules and measures network performance using automated testing.

---

## ⚙️ Requirements

* Mininet
* POX Controller
* Open vSwitch
* Python 3

---

## 📁 Project Files

* `my_topology.py` → Defines custom network topology (single / linear)
* `my_controller.py` → Implements SDN logic using OpenFlow
* `measure_performance.py` → Runs automated tests (ping + iperf)

---

## 📍 Controller Setup (IMPORTANT)

Place `my_controller.py` inside the POX directory:

```
~/pox/pox/my_controller.py
```

### Copy command:

```
cp my_controller.py ~/pox/pox/
```

---

## ▶️ How to Run

### Step 1: Start POX Controller

Open Terminal 1:

```
cd ~/pox
python3 pox.py my_controller
```

---

### Step 2: Run Network and Tests

Open Terminal 2:

```
sudo python3 measure_performance.py
```

---

## 🧪 What the Script Does

* Starts Mininet topology
* Connects switches to controller
* Runs connectivity test (`pingall`)
* Measures bandwidth (`iperf`)
* Detects failures (controller issues, packet loss)

---

## 🖥️ Manual Testing (Optional)

Run:

```
sudo python3 my_topology.py
```

Inside Mininet CLI:

```
pingall
iperf h1 h2
sh ovs-ofctl dump-flows s1
```

---

## 🧠 Controller Logic

The controller implements a learning switch:

* Learns MAC → port mapping
* Installs flow rules dynamically
* Uses OpenFlow match-action rules
* Floods packets if destination unknown

---

## 📊 Results

| Topology | Source | Destination | Bandwidth |
| -------- | ------ | ----------- | --------- |
| Single   | h1     | h2          | XX Mbps   |
| Linear   | h1     | h3          | XX Mbps   |

---

## 📸 Proof of Execution

### 🔹 Single Switch Topology

* Ping Test
  ![Single Ping](screenshots/1.png)

* Iperf Test
  ![Single Iperf](screenshots/2.png)

* Flow Table
  ![Single Flow](screenshots/3.png)

---

### 🔹 Linear Topology

* Ping Test
  ![Linear Ping](screenshots/4.png)

* Iperf Test
  ![Linear Iperf](screenshots/5.png)

* Flow Table
  ![Linear Flow](screenshots/6.png)

---

### 🔹 Tree Topology

* Ping Test
  ![Tree Ping](screenshots/7.png)

* Iperf Test
  ![Tree Iperf](screenshots/8.png)

* Flow Table
  ![Tree Flow](screenshots/9.png)

---

## ⚠️ Troubleshooting

* Run `sudo mn -c` if Mininet fails
* Ensure POX controller is running before starting Mininet
* If controller doesn’t start, check if `my_controller.py` is inside `~/pox/pox/`

---

## ✅ Conclusion

This project demonstrates SDN-based forwarding and shows how topology affects network performance. Automated testing ensures reliable validation of connectivity and bandwidth.
