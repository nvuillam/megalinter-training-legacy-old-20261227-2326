SELECT
    repo,
    avg(hours) AS average_hours,
    max(hours) AS worst
FROM waiting_times
WHERE day > current_date - 30
GROUP BY repo
ORDER BY average_hours DESC;

-- The dashboard shows every column: the list is not repeated here
SELECT * -- noqa: AM04
FROM waiting_times
WHERE repo = 'octo/demo';
