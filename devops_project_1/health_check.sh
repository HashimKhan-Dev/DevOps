#!/bin/bash
set -euo pipefail

# 1. Validate CLI argument
CONTAINER_NAME="${1:-}"

if [[ -z "$CONTAINER_NAME" ]]; then
    echo "Error: Container name is required." >&2
    echo "Usage: $0 <container_name>" >&2
    exit 1
fi

# 2. Probe the health endpoint
if ! curl -sf http://localhost:8080/health > /dev/null; then
    TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')
    
    # Grab logs, merge stderr/stdout, filter for ERROR, and prevent crash if none found
    ERROR_LOGS=$(docker logs "$CONTAINER_NAME" 2>&1 | grep "ERROR" || true)

    # Append incident report to log file
    {
        echo "[$TIMESTAMP] ALERT: $CONTAINER_NAME is unhealthy or unreachable."
        if [[ -n "$ERROR_LOGS" ]]; then
            echo "$ERROR_LOGS"
        else
            echo "No 'ERROR' lines found in container logs."
        fi
        echo "----------------------------------------"
    } >> incident.log

    echo "UNHEALTHY: Logged incident for $CONTAINER_NAME to incident.log" >&2
    exit 1
else
    echo "HEALTHY: $CONTAINER_NAME is responding."
fi
