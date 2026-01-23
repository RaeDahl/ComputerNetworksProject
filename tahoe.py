# Simulates TCP Tahoe algorithm

# imports
import pandas as pd

# constants
CSV_FILE = "tcpdata.csv"

def tcp_tahoe(tcp_data):
    #iterate through rows in tcp data

    # define starting variables
    congestion_window = 1 
    slow_start_threshold = 8
    ack_repeats = 0

    # check for packet loss
    # This is psuedocode that I'll make functional later
    # current_ack = row[ack]
    # if current_ack == last_ack:
    #   ack_repeats += 1
    # if ack_repeats >= 3:
    #   packet_loss = True
    # else:
    #   packet_loss = False
    # last_ack = current_ack

    if packet_loss: # TODO: figure out how to detect this
        # reset values
        slow_start_threshold = max(congestion_window // 2, 1) # half of congestion window with min of 1
        congestion_window = 1

    else:
        # update vals
        if congestion_window < slow_start_threshold:
            # slow start phase
            congestion_window *= 2
        else:
            # congestion avoidance phase
            congestion_window += 1

def import_csv():
    tcp_data = pd.read_csv(CSV_FILE)
    return tcp_data

#### MAIN ####
tcp_data = import_csv()
tcp_tahoe(tcp_data)