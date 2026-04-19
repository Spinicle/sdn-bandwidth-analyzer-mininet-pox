"""
SDN Controller Logic using POX.
Objective: Implement match-action flow rules and handle packet_in events.
Target: Fulfills 'SDN Logic & Flow Rule Implementation'
"""
from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

class OrangeLogic(object):
    def __init__(self, connection):
        # Store the connection to the switch
        self.connection = connection
        
        # Add listeners for OpenFlow events (like PacketIn)
        connection.addListeners(self)

        # Learning table: Maps MAC addresses to physical switch ports
        self.mac_to_port = {}

    def _handle_PacketIn(self, event):
        """
        Handles packets that don't match any existing flow table entry.
        Fulfills the 'Controller-switch interaction' requirement.
        """
        packet = event.parsed  # Parse the incoming packet
        
        # 1. Source Learning: Associate source MAC with the incoming port
        self.mac_to_port[packet.src] = event.port
        
        # 2. Check if the destination MAC is in our learning table
        if packet.dst in self.mac_to_port:
            port_out = self.mac_to_port[packet.dst]
            
            # 3. Create a Flow Rule (Match + Action)
            # This implements 'Explicit flow rules (OpenFlow)' 
            msg = of.ofp_flow_mod()
            
            # MATCH: Define matching criteria based on the packet
            msg.match = of.ofp_match.from_packet(packet)
            
            # ACTION: Tell the switch to output the packet to the known port
            msg.actions.append(of.ofp_action_output(port = port_out))
            
            # Set timeouts to keep the flow table clean
            msg.idle_timeout = 30  # Rule expires after 30s of inactivity
            msg.hard_timeout = 60  # Rule expires after 60s regardless of activity
            
            # Send the new rule to the switch
            self.connection.send(msg)
            log.info("Rule Installed: %s via Port %i", packet.dst, port_out)

            # Push the original packet out so it reaches its destination
            self.send_packet(event, port_out)
        else:
            # 4. Unknown Destination: Flood the packet to all ports
            self.send_packet(event, of.OFPP_FLOOD)

    def send_packet(self, event, port_out):
        """ Helper function to send a packet_out message to the switch """
        msg = of.ofp_packet_out()
        msg.data = event.ofp
        msg.actions.append(of.ofp_action_output(port = port_out))
        self.connection.send(msg)

def launch():
    """ Starts the controller logic when POX is executed """
    def start_switch(event):
        log.info("Switch %s connected. Initializing Orange Logic...", event.connection)
        OrangeLogic(event.connection)
    
    # Register the ConnectionUp event to start our logic when a switch joins
    core.openflow.addListenerByName("ConnectionUp", start_switch)