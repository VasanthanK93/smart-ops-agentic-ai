import os
from monitoring_agent.agent import MonitoringAgent
from context_agent.agent import ContextAgent
from reasoning_agent.agent import ReasoningAgent
from action_agent.agent import ActionAgent
from reporting_agent.agent import ReportingAgent

def main():
    """
    Main function to run the agentic orchestration system.
    """
    print("Starting Agentic AI Orchestration System...")

    # Setup paths
    base_dir = os.path.dirname(__file__)
    data_file = os.path.join(base_dir, 'data', 'mock_monitoring_data.csv')
    kb_file = os.path.join(base_dir, 'data', 'knowledge_base.txt')
    action_log_file = os.path.join(base_dir, 'action_log.json')

    # Initialize agents
    monitoring_agent = MonitoringAgent(data_source=data_file)
    context_agent = ContextAgent(knowledge_base_path=kb_file)
    reasoning_agent = ReasoningAgent(context_agent=context_agent)
    action_agent = ActionAgent(log_file=action_log_file)
    reporting_agent = ReportingAgent()

    # Main orchestration loop
    print("\n1. Monitoring Agent: Scanning for data...")
    monitoring_data = monitoring_agent.scan_data()
    print(f"   Found {len(monitoring_data)} records.")

    print("\n2. Reasoning Agent: Analyzing data for anomalies...")
    anomalies = reasoning_agent.analyze_data(monitoring_data)
    print(f"   Found {len(anomalies)} anomalies.")

    if anomalies:
        print("\n3. Action Agent: Executing actions for anomalies...")
        for anomaly in anomalies:
            action_agent.execute_action(anomaly)

        print("\n4. Reporting Agent: Generating report...")
        reporting_agent.generate_report(anomalies)
    else:
        print("\nNo anomalies detected. System run complete.")

    print("\nAgentic AI Orchestration System run finished.")

if __name__ == '__main__':
    main()
