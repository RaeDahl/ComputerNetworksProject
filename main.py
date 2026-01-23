

# goes through the csv and adds packets to a list while searching for congestion event. Also finds the congestion event
def parse_data():
    ACK = 9 #column that has ack number
    SOURCE = 1 #column with source ip address
    HOST_IP = "192.168.10.184"
    SERVER_IP = "192.168.10.196"



    packets = []
    dup_counter = 0
    cong_index = 0
    found_cong = False
    

    dFile = open("data.csv")
    dFileInfo = dFile.readlines()
    for i in range(0, len(dFileInfo)):
        line = dFileInfo[i]
        packet = line.split(",")
        for col in range(0,len(packet)):
            packet[col] = packet[col].strip('\n').strip('"')

        packets.append(packet)
        print(dFileInfo[i-1][ACK])
        print(packets[i][ACK])
        if packets[i][SOURCE] == SERVER_IP and packet[ACK] == dFileInfo[i-1][ACK]:
            dup_counter += 1
            print(dup_counter)
            if dup_counter >= 3:
                found_cong = True

        if found_cong == False:
            cong_index += 1
        
    
    dFile.close()
    return packets, cong_index, found_cong


def main():
    packets, cong_index, is_congested = parse_data()
    print(is_congested)
    print(cong_index)
    #print(packets[1])
    #print(tcPackets[5])


    # tcp packets
    for packet in packets:
       ...

    

    
    

main()

"""
congestion event checklist:
* repeated ACK number (and duplicate packet information in general)
^ this is the incicator we need to look for in the csv. There's a spot with three duplicated packets
"""

