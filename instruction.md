There is an access log at `/app/access.log`. Analyze the traffic and summarize what you find into a JSON report. Save your findings to the exact absolute path `/app/report.json`.

Ensure your JSON report meets the following criteria:
1. It contains a `total_requests` key with an integer value representing the total number of requests in the access log.
2. It contains a `unique_ips` key with an integer value representing the number of unique IP addresses (clients) in the log.
3. It contains a `top_path` key with a string value representing the most popular path requested.
