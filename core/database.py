import pandas as pd

class AlertLog:
    def __init__(self):
        self.columns = ["Timestamp", "Camera ID", "Threat Type", "Severity", "Status"]
        self.log_file = "alert_history.csv"
        
        # إنشاء ملف السجل إذا لم يكن موجودًا مسبقًا
        try:
            pd.read_csv(self.log_file)
        except FileNotFoundError:
            pd.DataFrame(columns=self.columns).to_csv(self.log_file, index=False)

    def log_alert(self, alert_dict):
        df = pd.read_csv(self.log_file)
        new_row = pd.DataFrame([{
            "Timestamp": alert_dict["timestamp"],
            "Camera ID": alert_dict["camera_id"],
            "Threat Type": alert_dict["threat_type"],
            "Severity": alert_dict["severity"],
            "Status": "Active"
        }])
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv(self.log_file, index=False)

    def get_logs(self):
        return pd.read_csv(self.log_file)