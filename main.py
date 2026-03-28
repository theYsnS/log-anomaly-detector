import argparse
from src.log_parser import LogParser
from src.feature_extractor import FeatureExtractor
from src.detector import AnomalyDetector
from src.alerter import AlertManager

def main():
    p = argparse.ArgumentParser(description="AI Log Anomaly Detector")
    p.add_argument("--mode", choices=["train", "monitor", "dashboard"], default="monitor")
    p.add_argument("--log-source", default="data/sample_logs.txt")
    p.add_argument("--port", type=int, default=5000)
    args = p.parse_args()

    parser = LogParser()
    extractor = FeatureExtractor()
    detector = AnomalyDetector()

    if args.mode in ("train", "monitor"):
        entries = parser.parse_file(args.log_source)
        print(f"Parsed {len(entries)} log entries")
        features = extractor.sliding_window_features(entries)
        if len(features) > 0:
            detector.train(features)
            anomalies = detector.detect_anomalies(features)
            print(f"Found {len(anomalies)} anomalies")
            alerter = AlertManager()
            for a in anomalies:
                alerter.alert(a)

if __name__ == "__main__": main()
