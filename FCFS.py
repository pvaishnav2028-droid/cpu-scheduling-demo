# Process class to hold process information
class Process:
    def __init__(self, pid, arrival_time, burst_time):
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.waiting_time = 0
        self.turnaround_time = 0

def fcfs_scheduling(processes):
    processes.sort(key=lambda x: x.arrival_time)  # Sort by arrival time
    current_time = 0
    gantt_chart = []

    for process in processes:
        if current_time < process.arrival_time:
            current_time = process.arrival_time  # CPU idle until process arrives
        
        process.waiting_time = current_time - process.arrival_time
        process.turnaround_time = process.waiting_time + process.burst_time
        current_time += process.burst_time
        
        gantt_chart.append((process.pid, current_time))

    # Display Gantt Chart
    print("\nGantt Chart:")
    print(" | ".join([p[0] for p in gantt_chart]))
    print("0", end="")
    for _, end_time in gantt_chart:
        print(f" -> {end_time}", end="")
    print("\n")

    # Display Process Table
    print(f"{'PID':<10}{'Arrival':<10}{'Burst':<10}{'Waiting':<10}{'Turnaround':<12}")
    for process in processes:
        print(f"{process.pid:<10}{process.arrival_time:<10}{process.burst_time:<10}{process.waiting_time:<10}{process.turnaround_time:<12}")

# Example usage
if __name__ == "__main__":
    # Define processes (PID, Arrival Time, Burst Time)
    processes = [
        Process('P1', 0, 4),
        Process('P2', 1, 3),
        Process('P3', 2, 1),
        Process('P4', 3, 2)
    ]

    fcfs_scheduling(processes)
