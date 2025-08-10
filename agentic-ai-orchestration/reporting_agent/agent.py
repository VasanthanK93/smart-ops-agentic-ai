import os
import sys

# Add the parent directory to the sys.path to allow imports from other agent directories
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

class ReportingAgent:
    def generate_report(self, anomalies):
        """
        Generates a human-readable report of anomalies.
        """
        if not anomalies:
            print("No anomalies to report.")
            return

        print("--- Anomaly Report ---")
        print(f"Total anomalies detected: {len(anomalies)}")
        print("----------------------")

        for i, anomaly in enumerate(anomalies, 1):
            print(f"\nAnomaly #{i}:")
            print(f"  Reason: {anomaly['reason']} (Severity: {anomaly['severity']})")
            print(f"  Source: {anomaly['record']['source']} - {anomaly['record']['metric_name']}")
            print(f"  Timestamp: {anomaly['record']['timestamp']}")
            print(f"  Metric Value: {anomaly['record']['metric_value']}")
            print("  Context:")
            for line in anomaly['context']:
                print(f"    - {line}")

        print("\n--- End of Report ---")


if __name__ == '__main__':
    # Example usage:
    agent = ReportingAgent()

    # Mock anomaly data
    mock_anomalies = [
        {
            "record": {
                "timestamp": "2025-08-10T13:31:00Z",
                "source": "Prometheus",
                "metric_name": "memory_usage",
                "metric_value": "0.92",
                "log_level": "error"
            },
            "reason": "High Memory Usage",
            "severity": "critical",
            "context": [
                "Memory usage above 90% is critical and can lead to system instability. Consider restarting the application or increasing memory allocation."
            ]
        },
        {
            "record": {
                "timestamp": "2025-08-10T13:32:00Z",
                "source": "Splunk",
                "metric_name": "database_errors",
                "metric_value": "10",
                "log_level": "critical"
            },
            "reason": "Log level is critical",
            "severity": "critical",
            "context": [
                "Database errors are critical and can lead to data loss. The database administrator should be notified immediately."
            ]
        }
    ]

    agent.generate_report(mock_anomalies)
