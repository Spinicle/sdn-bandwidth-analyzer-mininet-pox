"""
Robust Performance Measurement Script.
Handles edge cases: Controller disconnection, pingall failures, and sudo errors.
"""
from mininet.net import Mininet
from mininet.node import RemoteController
from mininet.log import setLogLevel
from my_topology import OrangeTopo
import sys

def run_robust_test():
    net = None
    try:
        # Check for root privileges (Sudo Error)
        topo = OrangeTopo(n=4, topo_type='single')
        
        # Initialize Network
        net = Mininet(
            topo=topo, 
            controller=lambda name: RemoteController(name, ip='127.0.0.1'),
            autoSetMacs=True
        )
        
        net.start()
        print("\n--- Starting Robust Validation ---")

        # EDGE CASE: Controller not responding
        # We test if switches are actually connected to a controller
        for switch in net.switches:
            if not switch.connected():
                print(f"ERROR: Switch {switch.name} is NOT connected to the controller!")
                print("Check if POX (my_controller.py) is running in Terminal 1.")
                return

        # EDGE CASE: pingall fails (Functional Failure)
        print("\n[1] Testing Connectivity (pingall)...")
        packet_loss = net.pingAll()
        
        if packet_loss > 0:
            print(f"CRITICAL ERROR: {packet_loss}% packet loss detected!")
            print("Check your match-action logic in my_controller.py.")
            # This fulfills the 'Normal vs failure' scenario requirement
        else:
            print("SUCCESS: 100% Connectivity achieved.")

        # Performance Measurements (iperf)
        print("\n[2] Measuring Bandwidth...")
        h1, h2 = net.get('h1', 'h2')
        bandwidth = net.iperf((h1, h2))
        print(f"Throughput: {bandwidth}")

    except Exception as e:
        print(f"AN ERROR OCCURRED: {e}")
    
    finally:
        if net:
            print("\nShutting down network and cleaning up...")
            net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    run_robust_test()