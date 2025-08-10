import os
import sys

# Add the parent directory to the sys.path to allow imports from other agent directories
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from monitoring_agent.agent import MonitoringAgent
from context_agent.agent import ContextAgent

class ReasoningAgent:
    def __init__(self, context_agent):
        self.context_agent = context_agent

    def analyze_data(self, monitoring_data):
        """
        Analyzes monitoring data to identify anomalies.
        """
        anomalies = []
        for record in monitoring_data:
            anomaly = self._check_for_anomaly(record)
            if anomaly:
                anomalies.append(anomaly)
        return anomalies

    def _check_for_anomaly(self, record):
        """
        Checks a single record for anomalies based on predefined rules.
        """
        metric_name = record.get('metric_name')
        try:
            metric_value = float(record.get('metric_value'))
        except (ValueError, TypeError):
            metric_value = None

        log_level = record.get('log_level')

        # Rule-based anomaly detection
        if metric_name == 'cpu_usage' and metric_value is not None and metric_value > 0.9:
            return self._create_anomaly(record, "High CPU Usage", "critical")
        if metric_name == 'memory_usage' and metric_value is not None and metric_value > 0.9:
            return self._create_anomaly(record, "High Memory Usage", "critical")
        if metric_name == 'disk_space' and metric_value is not None and metric_value > 0.95:
            return self._create_anomaly(record, "Low Disk Space", "critical")
        if log_level in ['error', 'critical']:
            return self._create_anomaly(record, f"Log level is {log_level}", log_level)

        return None

    def _create_anomaly(self, record, reason, severity):
        """
        Creates an anomaly dictionary with context.
        """
        query = record.get('metric_name') or record.get('source')
        context = self.context_agent.get_context(query)
        return {
            "record": record,
            "reason": reason,
            "severity": severity,
            "context": context
        }

if __name__ == '__main__':
    # Example usage:
    # Setup paths
    base_dir = os.path.dirname(__file__)
    data_file = os.path.join(base_dir, '..', 'data', 'mock_monitoring_data.csv')
    kb_file = os.path.join(base_dir, '..', 'data', 'knowledge_base.txt')

    # Initialize agents
    monitoring_agent = MonitoringAgent(data_source=data_file)
    context_agent = ContextAgent(knowledge_base_path=kb_file)
    reasoning_agent = ReasoningAgent(context_agent=context_agent)

    # Get data and analyze
    monitoring_data = monitoring_agent.scan_data()
    anomalies = reasoning_agent.analyze_data(monitoring_data)

    if anomalies:
        print("Reasoning Agent identified the following anomalies:")
        for anomaly in anomalies:
            print(f"  - Record: {anomaly['record']}")
            print(f"    Reason: {anomaly['reason']}")
            print(f"    Severity: {anomaly['severity']}")
            print(f"    Context: {anomaly['context']}")
    else:
        print("No anomalies identified.")
