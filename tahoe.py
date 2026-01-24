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
    slow_start_threshold = 64
    ack_repeats = 0
    last_ack = None
    packet_loss = False
    phase = "slow start"

    #init clock
    start = time.perf_counter()

    # init output csv
    with open(OUTPUT_PATH, mode='w') as output:
        writer = csv.writer(output)

        # write headers
        columns = ["ack", "loss", "cwnd", "ssthresh", "phase", "tcp delta?", "no", "source", "dest", "comm_time", "run_time"]
        writer.writerow(columns)

        # iterate through rows in tcp data
        for index, row in tcp_data.iterrows():

            num = row['No.']
            source = row['Source']
            dest = row['Destination']
            commTime = row['Time']

            # check for packet loss
            current_ack = row["ACK"]
            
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
            runtime = time.perf_counter() - start
            current_row = [current_ack, packet_loss, congestion_window, slow_start_threshold, phase, num, source, dest, commTime, runtime]
            writer.writerow(current_row)

def import_csv():
    tcp_data = pd.read_csv(CSV_FILE)
    return tcp_data

def display_graph():
    #load output for display
    df = pd.read_csv(OUTPUT_PATH)

    #plot CWND vs time
    plt.figure()
    plt.plot(df["comm_time"], df["cwnd"])
    plt.xlabel("Time in seconds")
    plt.ylabel("CWND")
    plt.title("TCP Tahoe: CWND vs time")
    plt.show()

#### MAIN ####
tcp_data = import_csv()
tcp_tahoe(tcp_data)
display_graph()
