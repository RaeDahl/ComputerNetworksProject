# Simulates TCP Tahoe algorithm

# define starting variables
congestion_window = 1 
slow_start_threshold = 8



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