from datetime import datetime, timezone

from db import get_connection


def at(hour, minute, second=0):
    """Return a timestamp on 31 Dec 2026 at the given time (UTC)."""
    return datetime(2026, 12, 31, hour, minute, second, tzinfo=timezone.utc)


# (ts, service, level, message, error_type, latency_ms, request_id)
SAMPLE_LOGS = [
    (at(10, 0, 5), "cart", "INFO", "Item added to cart", None, 45, "req-001"),
    (at(10, 2, 10), "payment", "INFO", "Payment authorised", None, 320, "req-002"),
    (at(10, 5, 30), "auth", "INFO", "User logged in", None, 80, "req-003"),
    (at(10, 12, 1), "payment", "ERROR", "Payment gateway timeout", "GATEWAY_TIMEOUT", 5000, "req-004"),
    (at(10, 12, 40), "payment", "ERROR", "Payment gateway timeout", "GATEWAY_TIMEOUT", 5000, "req-005"),
    (at(10, 13, 15), "payment", "WARN", "Retrying payment request", None, 2100, "req-006"),
    (at(10, 14, 2), "inventory", "INFO", "Stock updated", None, 60, "req-007"),
    (at(10, 15, 20), "payment", "ERROR", "Payment gateway timeout", "GATEWAY_TIMEOUT", 5000, "req-008"),
]

# (ts, service, metric, value)
SAMPLE_METRICS = [
    (at(10, 5), "payment", "latency_p95_ms", 350),
    (at(10, 15), "payment", "latency_p95_ms", 4800),
    (at(10, 5), "payment", "error_rate", 0.01),
    (at(10, 15), "payment", "error_rate", 0.42),
]

# (ts, service, version, description)
SAMPLE_DEPLOYMENTS = [
    (at(10, 10), "payment", "v2.4.1", "Switched to new payment gateway client"),
]


def load_sample_data():
    """Empty the tables, then insert a small test scenario."""
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE logs, metrics, deployments RESTART IDENTITY;")

            cur.executemany(
                """
                INSERT INTO logs (ts, service, level, message, error_type, latency_ms, request_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                SAMPLE_LOGS,
            )

            cur.executemany(
                "INSERT INTO metrics (ts, service, metric, value) VALUES (%s, %s, %s, %s)",
                SAMPLE_METRICS,
            )

            cur.executemany(
                "INSERT INTO deployments (ts, service, version, description) VALUES (%s, %s, %s, %s)",
                SAMPLE_DEPLOYMENTS,
            )
        conn.commit()

    print(f"Inserted {len(SAMPLE_LOGS)} logs, {len(SAMPLE_METRICS)} metrics, "
          f"{len(SAMPLE_DEPLOYMENTS)} deployment.")


if __name__ == "__main__":
    load_sample_data()