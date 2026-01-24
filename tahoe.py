# Simulates TCP Tahoe algorithm

# imports
import csv
import time
import pandas as pd
import matplotlib.pyplot as plt

# constants
CSV_FILE = "data.csv"
OUTPUT_PATH = "tahoe_output.csv"
HOST_IP = "192.168.10.184"
SERVER_IP = "192.168.10.196"

def tcp_tahoe(tcp_data):
    # define starting variables
    congestion_window = 1 
    slow_start_threshold = 8
    ack_repeats = 0
    last_ack = None

    # start clock
    initial_time = time.perf_counter()

    # init output csv
    with open(OUTPUT_PATH, mode='w') as output:
        writer = csv.writer(output)

        # write headers
        columns = ["ack", "loss", "cwnd", "ssthresh", "phase", "tcp delta?", "no", "source", "dest", "time"]
        writer.writerow(columns)

        # iterate through rows in tcp data
        for index, row in tcp_data.iterrows():

            num = row['No.']
            source = row['Source']
            dest = row['Destination']
            commTime = row['Time']

            # check for packet loss
            #print(row)
            current_ack = row['ACK'] # this might not be the right name I'm waiting for updated csv
            
            if current_ack == last_ack and source == SERVER_IP:
                ack_repeats += 1

            if ack_repeats >= 3:
              
                packet_loss = True
                ack_repeats = 0

                # reset values
                slow_start_threshold = max(congestion_window // 2, 1) # half of congestion window with min of 1
                congestion_window = 1
                phase = "slow start"

            else:
                packet_loss = False

                # update vals
                if congestion_window < slow_start_threshold:
                    phase = "slow start"
                    congestion_window *= 2
                    
                else:
                    phase = "congestion avoidance"
                    congestion_window += 1
 
            last_ack = current_ack

            # update outputs
            runtime = time.perf_counter() - initial_time
            current_row = [current_ack, packet_loss, congestion_window, slow_start_threshold, phase, runtime, num, source, dest, commTime]
            writer.writerow(current_row)

def import_csv():
    tcp_data = pd.read_csv(CSV_FILE)
    return tcp_data

def import_tahoe_csv():
    tahoe_data = pd.read_csv("tahoe_output.csv")
    return tahoe_data

#### MAIN ####
tcp_data = import_csv()

tcp_tahoe(tcp_data)

tahoe_data = import_tahoe_csv()


plt.figure()
plt.plot(tahoe_data["time"], tahoe_data["cwnd"])
plt.xlabel("Time in seconds")
plt.ylabel("bytes in flight")
plt.title("TCP Tahoe: CWND vs time")
plt.show()