SELECT
    timestamp as time,
    source_ip,
    country,
    COUNT(*) as attacks
FROM logs
WHERE timestamp > NOW() - INTERVAL '5 minutes'
GROUP BY time, source_ip, country;
