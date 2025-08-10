import os
import sys
import json

# Add the parent directory to the sys.path to allow imports from other agent directories
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

class ActionAgent:
    def __init__(self, log_file='action_log.json'):
        self.log_file = log_file

    def execute_action(self, anomaly):
        """
        Executes an action based on the identified anomaly.
        For now, it just logs the anomaly to a file.
        """
        severity = anomaly.get('severity')

        # In a real system, this is where you would integrate with other services
        # e.g., create a Jira ticket, send a Slack message, restart a service.

        print(f"ActionAgent: Taking action for anomaly: {anomaly.get('reason')} (Severity: {severity})")
        self._log_action(anomaly)

    def _log_action(self, anomaly):
        """
        Logs the action taken to a JSON file.
        """
        with open(self.log_file, 'a') as f:
            f.write(json.dumps(anomaly, indent=4))
            f.write('\n')
        print(f"Action logged to {self.log_file}")


if __name__ == '__main__':
    # Example usage:
    agent = ActionAgent()

    # Mock anomaly data
    mock_anomaly = {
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
    }

    agent.execute_action(mock_anomaly)
