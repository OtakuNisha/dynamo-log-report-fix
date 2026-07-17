You have an Apache access log at /app/access.log. Write a script that reads it and creates a JSON report at /app/report.json.

Each log line looks like this:
IP - - [timestamp] "METHOD PATH PROTOCOL" STATUS SIZE

Example:
192.168.1.1 - - [15/Jan/2024:10:30:45 +0000] "GET /index.html HTTP/1.1" 200 1024

Your JSON report must have these five fields:

1. total_requests: total number of log lines
2. unique_ips: number of different IP addresses
3. top_path: the most common path requested
4. status_counts: how many of each status code (like "200": 5, "404": 2)
5. bytes_sent: sum of all the response sizes

You can use Python or bash. Only use what comes with the base image. Save the output as /app/report.json.
