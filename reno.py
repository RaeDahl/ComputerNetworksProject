# Team Awesome Sauce
# Names: Blair Bourque, Caleb Davis, Rachel Dahl, Brandon Jones, Elia Browning

#imports
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "revised_data.csv"
OUTPUT_PATH = "reno_output.csv"

# load and sort data by time
df = pd.read_csv(CSV_FILE)
df = df.sort_values("Time")

# TCP Reno Implementation
congestion_window = 1               
slow_start_threshold = 64      
state = "slow start"

results = []

# loop through each of the columns 
for item, row in df.iterrows():
    time = row["Time"]
    stream = row["Stream"]
    ack = row["ACK"]
    dup_ack = row["Duplicate Ack"]
    dup_ack_num = row["Duplicate ACK #"]
    congestion_event = False

    #detect 3rd dup ack
    if dup_ack == 1 and dup_ack_num == 3:
        congestion_event = True
        
        # TCP Reno reaction
        slow_start_threshold = congestion_window / 2
        congestion_window = slow_start_threshold
        state = "congestion avoidance"
    else:
        # normal growth
        if state == "slow_start":
            congestion_window *= 2
            if congestion_window >= slow_start_threshold:
                state = "congestion avoidance"
        else:
            congestion_window += 1
    results.append({
        "time": time,
        "tcp.stream": stream,
        "tcp.ack": ack,
        "dup_ack": dup_ack,
        "dup_ack_num": dup_ack_num,
        "cwnd": congestion_window,
        "ssthresh": slow_start_threshold,
        "state": state,
        "congestion_event": congestion_event
    })
#output
out_df = pd.DataFrame(results)
out_df.to_csv(OUTPUT_PATH, index=False)

#load output for display
df = pd.read_csv(OUTPUT_PATH)

#plot CWND vs time
plt.figure()
plt.plot(df["time"], df["cwnd"])
plt.xlabel("Time in seconds")
plt.ylabel("CWND")
plt.title("TCP Reno: CWND vs time")
plt.show()

print("TCP: Renod.")
print(f"Output written to {OUTPUT_PATH}")
