\# Day 1 – Linux Command Drills



\*\*Environment:\*\* Ubuntu 22.04.3 LTS running on WSL2  

\*\*Purpose:\*\* Practise Linux commands used for troubleshooting EKS worker nodes and ECS tasks.



\## 1. Process Management



\*\*Command:\*\*

```bash

ps aux

```



\*\*Output:\*\* Successfully displayed running processes, including PID, CPU usage, memory usage, and command names.



\*\*When to use:\*\* Use this on an EKS node or ECS host to identify processes consuming excessive CPU or memory.



\## 2. Service Management



\*\*Command:\*\*

```bash

systemctl list-units --type=service --state=running

```



\*\*Output:\*\* Successfully listed 14 running services, including cron, rsyslog, systemd-journald, and systemd-resolved.



\*\*When to use:\*\* Use this to check whether required system services are running when troubleshooting a node.



\## 3. Service Logs



\*\*Command:\*\*

```bash

journalctl -n 20 --no-pager

```



\*\*Output:\*\* Successfully displayed the latest 20 system log entries, including system startup and service activity.



\*\*When to use:\*\* Use this to investigate service failures, restarts, and other system-level errors.



\## 4. Network Troubleshooting



\*\*Command:\*\*

```bash

ip addr

```



\*\*Output:\*\* Successfully displayed network interfaces. The primary interface `eth0` had IP address `172.31.218.43/20`.



\*\*When to use:\*\* Use this to inspect network interfaces and IP configuration when investigating connectivity issues on an EKS node.



\## 5. Disk and Filesystem



\*\*Command:\*\*

```bash

df -h

```



\*\*Output:\*\* Successfully displayed filesystem usage. The Ubuntu root filesystem `/` had approximately 1 TB total space and 1% usage. The Windows C: drive had 84% usage.



\*\*When to use:\*\* Use this to identify disk-space pressure that could affect container image downloads and workload execution.



\## 6. OS Identity



\*\*Command:\*\*

```bash

cat /etc/os-release

```



\*\*Output:\*\* Identified the operating system as Ubuntu 22.04.3 LTS (Jammy Jellyfish).



\*\*When to use:\*\* Use this to identify the operating system and version before selecting troubleshooting commands or package-management tools.



\## 7. Container Runtime Check



\*\*Command:\*\*

```bash

docker --version

```



\*\*Output:\*\* Docker was not installed in the WSL environment. The command returned `docker: command not found`.



\*\*When to use:\*\* Use this to check whether Docker CLI is available in an environment. On modern EKS nodes, the container runtime is commonly containerd, so Docker CLI availability alone does not establish runtime health.



\## 8. Kubernetes CLI Check



\*\*Command:\*\*

```bash

kubectl version --client

```



\*\*Output:\*\* kubectl was not installed in the WSL environment. The command returned `kubectl: command not found`.



\*\*When to use:\*\* Use this to verify whether the Kubernetes CLI is available before running commands to inspect pods, deployments, and cluster resources.



\---



\## Summary



\- Successfully executed six Linux troubleshooting commands.

\- Checked Docker and kubectl availability; neither was installed in this WSL environment.

\- Used Ubuntu 22.04.3 LTS on WSL2 for the exercises.

\- These checks were performed locally, not against an actual EKS node or ECS task.



\*\*Note:\*\* No additional tools were installed during the exercises.



