from scapy.all import sniff,Raw
import scapy.all as scapy


received_message = []

def process_packet(packet):
    try:
        if packet.haslayer(scapy.UDP):
            if packet.haslayer(Raw) and packet[Raw].load == b'Secret':
                port = packet[scapy.UDP].dport
                char = chr(port)
                received_message.append(char)
                print(char,end='')
    except:
        return

if __name__ == "__main__":
    print("Listening....")
    sniff(filter= "udp",prn=process_packet)
