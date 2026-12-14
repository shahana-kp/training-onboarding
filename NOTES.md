\# Day 1 – Linux Command Drills



\*\*Environment:\*\* Ubuntu 22.04.3 LTS running on WSL2  

\*\*Purpose:\*\* Practise Linux commands used for troubleshooting EKS worker nodes and ECS tasks.



\## 1. Process Management



\### Command 1

```bash

ps aux

```

\*\*Output:\*\* Successfully displayed running processes, including PID, CPU usage, memory usage, and command names.



\*\*When to use:\*\* Use this on an EKS node or ECS host to identify processes consuming excessive CPU or memory.



\### Command 2

```bash

ps -ef

```

\*\*Output:\*\* Successfully displayed processes with user IDs, parent process IDs (PPID), process IDs (PID), and command details.



\*\*When to use:\*\* Use this to inspect process relationships and identify which parent process started a problematic process.



\### Command 3

```bash

top

```

\*\*Output:\*\* Successfully displayed live system resource usage. The system showed approximately 99.4% CPU idle, 34 tasks, and memory utilization details.



\*\*When to use:\*\* Use this to monitor real-time CPU, memory, and process activity when investigating resource-intensive workloads.



\### Command 4

```bash

htop

```

\*\*Output:\*\* Successfully opened the interactive process-monitoring interface.



\*\*When to use:\*\* Use this for an interactive view of running processes and system resource consumption.



\## 2. Service Management



\### Command 1

```bash

systemctl list-units --type=service --state=running

```

\*\*Output:\*\* Successfully listed 14 running services, including cron, rsyslog, systemd-journald, and systemd-resolved.



\*\*When to use:\*\* Use this to check whether required system services are running when troubleshooting a node.



\### Command 2

```bash

systemctl status rsyslog

```

\*\*Output:\*\* Confirmed that the rsyslog service was loaded, enabled, and active (running).



\*\*When to use:\*\* Use this to inspect a service's current state, recent activity, and any reported errors.



\### Command 3

```bash

systemctl restart rsyslog

```

\*\*Output:\*\* Restart command executed. The service was subsequently checked using `systemctl status rsyslog`.



\*\*When to use:\*\* Use this to restart a service that is malfunctioning, after assessing the impact of restarting it.



\### Command 4

```bash

systemctl status cron

```

\*\*Output:\*\* Displayed cron service logs, including service startup and scheduled-job activity.



\*\*When to use:\*\* Use this to verify whether the cron service is running when investigating scheduled jobs that are not executing.



\### Command 5

```bash

kill -9 7148

```

\*\*Output:\*\* Successfully terminated a test `sleep 300` process with PID 7148. Verified using `ps -p 7148`.



\*\*When to use:\*\* Use SIGKILL to forcibly terminate an unresponsive process when graceful termination is insufficient. Avoid using it on critical processes without understanding the impact.



\## 3. Service Logs



\### Command 1

```bash

journalctl -n 20 --no-pager

```

\*\*Output:\*\* Successfully displayed the latest 20 system log entries, including system startup and service activity.



\*\*When to use:\*\* Use this to investigate recent service failures, restarts, and other system-level errors.



\### Command 2

```bash

journalctl -xe --no-pager

```

\*\*Output:\*\* Executed to inspect detailed system logs and error information.



\*\*When to use:\*\* Use this to investigate systemd service failures and understand the context around system errors.



\### Command 3

```bash

journalctl --since "10 min ago" --no-pager

```

\*\*Output:\*\* Executed to retrieve logs generated within the last ten minutes.



\*\*When to use:\*\* Use this to narrow down log investigation to the period when an incident occurred.



\### Command 4

```bash

journalctl -u kubelet -f

```

\*\*Output:\*\* Not validated against an actual Kubernetes node because kubelet was not available in the local WSL environment.



\*\*When to use:\*\* Use this on an EKS worker node to continuously monitor kubelet logs and investigate node registration, pod startup, and container-management issues. Press Ctrl+C to stop following logs.



\## 4. Network Troubleshooting



\### Command 1

```bash

ip addr

```

\*\*Output:\*\* Successfully displayed network interfaces. The primary interface `eth0` had IP address `172.31.218.43/20`.



\*\*When to use:\*\* Use this to inspect network interfaces and IP configuration when investigating connectivity issues on an EKS node.



\### Command 2

```bash

ip a

```

\*\*Output:\*\* Successfully displayed network interfaces, including loopback and `eth0`.



\*\*When to use:\*\* Use this to quickly inspect network interfaces, assigned IP addresses, and interface status.



\### Command 3

```bash

ip route

```

\*\*Output:\*\* Successfully displayed routing information. The default route was through `172.31.208.1` using `eth0`.



\*\*When to use:\*\* Use this to inspect routing configuration when troubleshooting connectivity between nodes, services, and external endpoints.



\### Command 4

```bash

ss -tulpn

```

\*\*Output:\*\* Executed to inspect listening TCP and UDP sockets and associated processes.



\*\*When to use:\*\* Use this to identify listening ports and services when investigating port conflicts or connectivity problems.



\### Command 5

```bash

curl -v https://example.com

```

\*\*Output:\*\* Successful HTTPS connection. TLS certificate verification passed, and the server returned HTTP/2 200.



\*\*When to use:\*\* Use this to troubleshoot HTTP/HTTPS connectivity, inspect TLS handshakes, and examine server response headers.



\### Command 6

```bash

dig example.com

```

\*\*Output:\*\* DNS lookup succeeded with status `NOERROR`. Two IPv4 addresses were returned.



\*\*When to use:\*\* Use this to investigate DNS resolution issues affecting applications and services.



\### Command 7

```bash

nslookup example.com

```

\*\*Output:\*\* Successfully resolved the domain to IPv4 and IPv6 addresses.



\*\*When to use:\*\* Use this to verify DNS resolution and identify whether a hostname maps to the expected IP addresses.



\### Command 8

```bash

tcpdump -i eth0 port 443

```

\*\*Output:\*\* Packet capture started successfully on `eth0`. A five-second capture using `timeout` recorded zero matching packets.



\*\*When to use:\*\* Use this to capture and inspect network traffic on a specific interface and port when investigating connectivity or TLS-related issues.



\## 5. Disk and Filesystem



\### Command 1

```bash

df -h

```

\*\*Output:\*\* Successfully displayed filesystem usage. The Ubuntu root filesystem `/` had approximately 1 TB total space and 1% usage. The Windows C: drive had 84% usage.



\*\*When to use:\*\* Use this to identify disk-space pressure that could affect container image downloads and workload execution.



\### Command 2

```bash

du -sh \*

```

\*\*Output:\*\* Reported the `snap` directory as occupying 36K.



\*\*When to use:\*\* Use this to identify how much disk space individual directories consume.



\### Command 3

```bash

find / -size +100M

```

\*\*Output:\*\* Found files larger than 100 MB, including Windows application files, Android emulator images, and Gradle cache files. Some Windows system paths returned permission-denied messages. The scan was stopped using Ctrl+C.



\*\*When to use:\*\* Use this to locate unusually large files that may be contributing to disk-space consumption.



\### Command 4

```bash

lsblk

```

\*\*Output:\*\* Successfully listed WSL virtual block devices, including the root filesystem disk and swap disk.



\*\*When to use:\*\* Use this to inspect available block devices, disk sizes, and mount points when troubleshooting storage issues.



\## 6. OS Identity and Package Management



\### Command 1

```bash

cat /etc/os-release

```

\*\*Output:\*\* Identified the operating system as Ubuntu 22.04.3 LTS (Jammy Jellyfish).



\*\*When to use:\*\* Use this to identify the operating system and version before selecting troubleshooting commands or package-management tools.



\### Command 2

```bash

yum list installed

```

\*\*Output:\*\* Command not found. Yum is not installed in this Ubuntu environment.



\*\*When to use:\*\* Use this on RHEL-based systems to inspect installed packages.



\### Command 3

```bash

dnf list installed

```

\*\*Output:\*\* Command not found. DNF is not installed in this Ubuntu environment.



\*\*When to use:\*\* Use this on modern RHEL-based distributions to inspect installed packages.



\### Command 4

```bash

rpm -qa

```

\*\*Output:\*\* Command not found. RPM is not installed in this Ubuntu environment.



\*\*When to use:\*\* Use this on RPM-based Linux distributions to list installed packages.



\## 7. Container Runtime



\### Command 1

```bash

docker --version

```

\*\*Output:\*\* Docker was not installed in the WSL environment. The command returned `docker: command not found`.



\*\*When to use:\*\* Use this to check whether Docker CLI is available in an environment. On modern EKS nodes, the container runtime is commonly containerd, so Docker CLI availability alone does not establish runtime health.



\### Command 2

```bash

crictl ps

```

\*\*Output:\*\* Not available because `crictl` was not installed in the WSL environment.



\*\*When to use:\*\* Use this on a node with a CRI-compatible container runtime to list running containers.



\### Command 3

```bash

crictl logs <container>

```

\*\*Output:\*\* Not executed because `crictl` was unavailable and no container ID was available.



\*\*When to use:\*\* Use this to inspect container logs directly when troubleshooting a failing container on a Kubernetes node.



\### Command 4

```bash

crictl inspect <container>

```

\*\*Output:\*\* Not executed because `crictl` was unavailable and no container ID was available.



\*\*When to use:\*\* Use this to inspect container configuration and runtime state when investigating container-level issues.



\## 8. Kubernetes CLI and Node Troubleshooting



\### Command 1

```bash

kubectl version --client

```

\*\*Output:\*\* kubectl was not installed in the WSL environment. The command returned `kubectl: command not found`.



\*\*When to use:\*\* Use this to verify whether the Kubernetes CLI is available before running commands to inspect pods, deployments, and cluster resources.



\### Command 2

```bash

kubectl exec -it <pod> -- /bin/bash

```

\*\*Output:\*\* Not executed because kubectl and an accessible Kubernetes cluster were unavailable.



\*\*When to use:\*\* Use this to open an interactive shell inside a running pod for application-level troubleshooting.



\### Command 3

```bash

kubectl debug node/<node> -it --image=busybox

```

\*\*Output:\*\* Not executed because kubectl and an accessible Kubernetes cluster were unavailable.



\*\*When to use:\*\* Use this to start a debugging container on a Kubernetes node when investigating node-level issues.



\## 9. ECS-Specific Troubleshooting



\### Command 1

```bash

aws ecs execute-command --interactive --command "/bin/sh"

```

\*\*Output:\*\* Not executed. AWS CLI, authenticated access, and an actual ECS task were not available in the WSL environment.



\*\*When to use:\*\* Use this to open an interactive shell inside an ECS container for application troubleshooting.



\### Command 2

```bash

aws ecs describe-tasks

```

\*\*Output:\*\* Not executed because AWS CLI and ECS task details were unavailable.



\*\*When to use:\*\* Use this to inspect ECS task status, configuration, and failure details.



\### Command 3

```bash

aws logs tail <log-group> --follow

```

\*\*Output:\*\* Not executed because AWS CLI and an actual CloudWatch log group were unavailable.



\*\*When to use:\*\* Use this to continuously monitor application logs from an ECS service in CloudWatch.



\---



\## Summary



\- Practised Linux process and service management, including process inspection, service status, service restart, and safe process termination.

\- Practised system log inspection using `journalctl`.

\- Practised network troubleshooting using `ip`, `ss`, `curl`, `dig`, `nslookup`, and `tcpdump`.

\- Practised disk and filesystem inspection using `df`, `du`, `find`, and `lsblk`.

\- Identified Ubuntu 22.04.3 LTS as the operating system.

\- Checked Docker and Kubernetes CLI availability.

\- Identified commands unavailable in the local WSL environment, including `crictl`, `kubectl`, and AWS CLI commands.

\- Identified RHEL-specific package commands (`yum`, `dnf`, and `rpm`) as unavailable on Ubuntu.

\- EKS-, ECS-, and container-runtime-specific commands remain to be practised in the appropriate AWS environment.



\*\*Environment note:\*\* All local command exercises were performed on Ubuntu 22.04.3 LTS running on WSL2, not on an actual EKS worker node or ECS task.



\*\*Note:\*\* No additional tools were installed during the exercises.

