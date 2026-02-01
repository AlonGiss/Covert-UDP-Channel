from scapy.all import send, IP, UDP,Raw


def send_secret_message(message):
    for char in message:
        port = ord(char)
        packet = IP(dst="192.168.56.101") / UDP(sport=1234, dport=port) /Raw(load= b'Secret')
        packet.show()
        send(packet)
        print(f"Port {port}  Char: {char})")

if __name__ == "__main__":
    message = input("Message: ")
    send_secret_message(message)
    print("SENT!!")

