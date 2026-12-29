# Prometheus starting points

The metric and label names below are common ones. Look up what this system calls them first.

Share of requests that fail:

```promql
sum(rate(http_requests_total{status=~"5.."}[5m])) / sum(rate(http_requests_total[5m]))
```

The slowest 5% for each route:

```promql
histogram_quantile(0.95, sum by (le, route) (rate(http_request_duration_seconds_bucket[5m])))
```

Memory for each pod:

```promql
sum by (pod) (container_memory_working_set_bytes{namespace="shop", container!=""})
```

A job that hasn't finished in 26 hours:

```promql
time() - max(job_last_success_timestamp_seconds{job="nightly-import"}) > 26 * 3600
  or absent(job_last_success_timestamp_seconds{job="nightly-import"})
```

The second line matters. If the job has never finished, or stopped reporting, the first line returns nothing and the alert stays quiet.

## Usual mistakes

- Using a counter without `rate()`. A counter only goes up, so the raw number means little.
- Taking `rate()` after `sum()`. Restarts then look like huge drops. Use `rate()` first.
- A window shorter than about four times the scrape interval, which leaves gaps.
- Averaging percentiles from several servers. Add the buckets together, then take the percentile.
- Dividing when there's no traffic, which gives no result. Decide what the alert should do then.
- Leaving `le` out of `sum by` when using `histogram_quantile`.
- Adding a label with endless values, such as a user ID. It can bring Prometheus down.
