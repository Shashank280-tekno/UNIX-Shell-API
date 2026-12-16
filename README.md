# Unix Shell API & System Resource Telemetry

A collection of Unix/Linux diagnostic shell commands and automated scripts for analyzing CPU scheduling, virtual memory management, and resource bottlenecks.

## Included Benchmark (`system_benchmark.sh`)

1. **System Specifications & Baseline Hardware:** Captures kernel version, processor topology, and physical/swap memory capacity (`uname`, `lscpu`, `free -h`).
2. **Idle Baseline Telemetry:** Records resting run-queue depth, context switches, page cache allocation, and CPU idle percentages (`free -m`, `vmstat`, `top`).
3. **Simulated Peak Load & Stress Testing:** Spawns concurrent background worker processes (`yes > /dev/null`) to measure CPU saturation (`%us`, `%sy`, `%id`) and scheduler contention before cleanly terminating workers (`killall`).

## Usage on Unix/Linux

```bash
chmod +x system_benchmark.sh
./system_benchmark.sh
```
