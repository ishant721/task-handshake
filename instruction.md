Parse the access log located at `/app/access.log` to extract key traffic metrics and write the summary to a JSON file at `/app/report.json`.

The task is successful when the following criteria are met:
1. The output file `/app/report.json` exists and is a valid JSON file.
2. The report contains a `"total_requests"` key with the correct integer count of requests in the log file.
3. The report contains a `"unique_ips"` key with the correct integer count of unique client IP addresses in the log file.
4. The report contains a `"top_path"` key with the string value of the most frequently requested path.
