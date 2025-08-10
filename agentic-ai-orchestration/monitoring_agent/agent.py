import csv
import os

class MonitoringAgent:
    def __init__(self, data_source):
        self.data_source = data_source

    def scan_data(self):
        """
        Scans the data source and returns a list of records.
        """
        if not os.path.exists(self.data_source):
            print(f"Error: Data source not found at {self.data_source}")
            return []

        with open(self.data_source, 'r') as f:
            reader = csv.DictReader(f)
            return list(reader)

if __name__ == '__main__':
    # Example usage:
    data_file = os.path.join(os.path.dirname(__file__), '..', 'data', 'mock_monitoring_data.csv')
    agent = MonitoringAgent(data_source=data_file)
    data = agent.scan_data()
    if data:
        print("Monitoring Agent scanned the following data:")
        for row in data:
            print(row)
