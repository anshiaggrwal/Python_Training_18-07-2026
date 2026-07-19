'''
7. Server Health Monitoring Decision
Input:
•	CPU usage
•	memory usage
•	disk usage
•	network latency
Rules:
•	If CPU > 90 and memory > 85 → Critical alert
•	If disk > 95 → Storage critical
•	If latency > threshold → Network issue
•	Else classify as healthy / warning / critical

'''

cpu_usage = float(input("Enter CPU usage (%): "))
memory_usage = float(input("Enter memory usage (%): ")) 
disk_usage = float(input("Enter disk usage (%): "))
network_latency = float(input("Enter network latency (ms): "))
threshold_latency = 100  

alert = ""
if cpu_usage > 90 and memory_usage > 85:
    alert += "Critical alert: High CPU and Memory usage\n"
if disk_usage > 95:
    alert += "Storage critical: Disk usage above 95%\n"
if network_latency > threshold_latency:
    alert += "Network issue: Latency above threshold\n"

if alert != "":
    print(alert)
else:
    print("Server is healthy.")