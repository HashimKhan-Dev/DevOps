#!/bin/bash
# ^ This is called a "Shebang". It tells Linux: "Use the Bash program to run this file."

# 1. VARIABLES (Like Python, no type declaration needed)
# CRITICAL RULE: Never put spaces around the '=' sign!
server_name="prod-web-01"
cpu_usage=85

# 2. PRINTING TO SCREEN (print() in Python -> echo in Bash)
# Use a '$' sign in front of a variable name to read its value.
echo "Checking status for: $server_name"

#[============================================================================================]
#[============================================================================================]



#!/bin/bash

cpu_usage=85

# Python equivalent: if cpu_usage > 80:
# Note: Spaces inside the brackets [ ] are MANDATORY!
# -gt means "Greater Than" (We use -gt, -lt, -eq for numbers in Bash)
if [ $cpu_usage -gt 80 ]; then
    echo "ALERT: High CPU usage detected!"
else
    echo "CPU usage is normal."
fi
# ^ 'fi' closes the if-statement.

#[============================================================================================]
#[============================================================================================]


#!/bin/bash
# Create a list of servers (space-separated, no commas!)
servers="web-01 web-02 db-01"

# Python equivalent: for server in servers:
for server in $servers; do
    echo "Pinging $server..."
    # In a real job, you would run: ping -c 1 $server
done
# ^ 'done' closes the loop.


#[============================================================================================]
#[============================================================================================]


2026-11-11 INFO User logged in
2026-11-11 ERROR Database connection failed
2026-11-11 WARN Disk space at 85%

#grep searches for lines matching a pattern. Think of it like if "ERROR" in line: in Python.
#sed (Stream Editor) modifies text on the fly. Think of it like .replace() in Python.
#awk splits lines into columns (by spaces by default) and lets you grab specific pieces.
# Think of it like .split()[1] in Python.


# Find only the lines that contain the word "ERROR" in server.log
grep "ERROR" server.log

# Output: 2026-11-11 ERROR Database connection failed


# Replace the word "ERROR" with "CRITICAL" in server.log
# Syntax: s/find_this/replace_with_this/
sed 's/ERROR/CRITICAL/' server.log

# Output: 2026-11-11 CRITICAL Database connection failed


# Print only the 2nd column ($2) and 3rd column ($3) from server.log
# Note: $1 is the date, $2 is the log level, $3 is the first word of the message
awk '{print $2, $3}' server.log

# Output:
# INFO User
# ERROR Database
# WARN Disk

#!/bin/bash
set -euo pipefail
# -e : Exit immediately if any command fails (like Python raising an exception)
# -u : Treat unset/missing variables as an error (prevents typos from wiping folders!)
# -o pipefail : If a command in a pipe (|) fails, fail the whole line


#[============================================================================================]
#[============================================================================================]


#!/bin/bash
set -euo pipefail

# Python equivalent: environment = sys.argv[1]
environment=$1

# Check if the user forgot to pass an argument (-z means "is empty")
if [ -z "$environment" ]; then
    echo "Error: Please provide an environment (e.g., ./deploy.sh prod)"
    exit 1 # Exit with error code 1 (0 means success, anything else means failure)
fi

echo "Deploying to $environment..."

#[============================================================================================]
#[============================================================================================]



# '>' OVERWRITES the file (like Python 'w' mode)
echo "Server check started" > audit.log

# '>>' APPENDS to the bottom of the file (like Python 'a' mode)
echo "CPU is healthy" >> audit.log

# Send noisy output to '/dev/null' (the Linux black hole) when you don't want to see it
ping -c 1 google.com > /dev/null


#[============================================================================================]
#[============================================================================================]


10.0.0.12 - GET /api/login 200
192.168.1.50 - POST /api/pay 500
10.0.0.12 - GET /api/dashboard 200
192.168.1.50 - POST /api/pay 500

# Step 1: grep filters ONLY lines with "500"
# Step 2: awk grabs the 1st column ($1 = the IP address)
# Step 3: sed replaces "192.168.1.50" with "BLOCKED_IP" (just to show how sed fits in)
grep "500" access.log | awk '{print $1}' | sed 's/192.168.1.50/BLOCKED_IP/'

# Output:
# BLOCKED_IP
# BLOCKED_IP
