"""
Mininet Topology Script.
Objective: Define and launch the network topology.
Target: Fulfills 'Problem Understanding & Setup'
"""
from mininet.net import Mininet
from mininet.node import RemoteController
from mininet.cli import CLI
from mininet.topo import Topo
from mininet.log import setLogLevel

class OrangeTopo(Topo):
    """
    Custom Topology class.
    Adjust 'topo_type' to compare 'single' vs 'linear' performance.
    """
    def build(self, n=3, topo_type='single'):
        if topo_type == 'single':
            # Single Switch Topology: All hosts connect to one switch
            s1 = self.addSwitch('s1')
            for i in range(n):
                h = self.addHost('h%s' % (i + 1))
                self.addLink(h, s1)
        
        elif topo_type == 'linear':
            # Linear Topology: Switches connected in a chain
            last_s = None
            for i in range(n):
                s = self.addSwitch('s%s' % (i + 1))
                h = self.addHost('h%s' % (i + 1))
                self.addLink(h, s)
                if last_s:
                    self.addLink(last_s, s)
                last_s = s

def start_net():
    # Initialize the topology (change type to 'linear' for comparison)
    topo = OrangeTopo(n=3, topo_type='single')

    # Create the network pointing to the local POX controller
    net = Mininet(
        topo=topo,
        controller=lambda name: RemoteController(name, ip='127.0.0.1'),
        autoSetMacs=True  # Simplifies MAC addresses for easier debugging
    )

    net.start()
    print("\n*** Topology deployed. Running CLI for manual testing.")
    CLI(net)  # Opens the mininet> prompt
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    start_net()