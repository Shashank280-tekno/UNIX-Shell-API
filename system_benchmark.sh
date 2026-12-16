#!/bin/bash
# Unix CPU and Memory Usage Analysis Benchmark Script

echo "=========================================="
echo "1. SYSTEM SPECIFICATIONS & BASELINE HARDWARE"
echo "=========================================="
uname -a && lscpu | grep -E "Model name|CPU\(s\)|Thread" && free -h

echo -e "\n=========================================="
echo "2. IDLE BASELINE TELEMETRY CAPTURE"
echo "=========================================="
free -m && vmstat 1 3 && top -b -n 1 | head -n 15

echo -e "\n=========================================="
echo "3. SIMULATED PEAK LOAD & STRESS TESTING"
echo "=========================================="
for i in {1..4}; do yes > /dev/null & done && sleep 2 && top -b -n 1 | head -n 15 && killall yes
