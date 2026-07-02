# Log Report

Read the Apache access log from `/app/access.log` and generate `/app/report.json`.

The output file must be valid JSON.

## Success Criteria

1. Create `/app/report.json`.
2. Set `total_requests` to the correct number of requests.
3. Set `unique_ips` to the correct number of unique client IP addresses.
4. Set `top_path` to the most frequently requested URL path.
5. The JSON must contain exactly the fields `total_requests`, `unique_ips`, and `top_path`.