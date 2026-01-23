# goes through the csv and filters out TCP packets, then writes them to a new file

import pyshark



def parse_data():
    packets = []
    tcPackets = []
    ipPackets = []

    
    dFile = open("data.csv")
    for line in dFile:
        packet = line.split(",")
        for col in range(0,len(packet)):
            packet[col] = packet[col].strip('\n').strip('"')

        packets.append(packet)
        if packet[3] == "TCP":
            tcPackets.append(packet)
        else:
            ipPackets.append()
    
    dFile.close()
    return packets, tcPackets


def main():
    packets, tcPackets = parse_data()
    #print(packets[1])
    #print(tcPackets[5])

    tcpFile = open("tcpdata.csv", "w")
    tcpFileReader = open("tcpdata.csv", "rb+")

    # header information
    for item in packets[0]:
        tcpFile.write('"' + item + '"' + ",")
    tcpFile.write("\n")

    # tcp packets
    for packet in tcPackets:
        for item in packet:
            tcpFile.write(item + ",")
        tcpFile.write("\n")

    

    
    

main()

"""
congestion event checklist:
* repeated ACK number (and duplicate packet information in general)
^ this is the incicator we need to look for in the csv. There's a spot with three duplicated packets
"""

