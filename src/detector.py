import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

class AnomalyDetector:
    def __init__(self, contamination=0.05):
        self.model = IsolationForest(contamination=contamination, random_state=42)
        self.scaler = StandardScaler()
        self._fitted = False

    def train(self, features):
        if len(features) == 0: return
        scaled = self.scaler.fit_transform(features)
        self.model.fit(scaled)
        self._fitted = True

    def predict(self, features):
        if not self._fitted: raise RuntimeError("Model not trained")
        scaled = self.scaler.transform(features)
        scores = self.model.decision_function(scaled)
        labels = self.model.predict(scaled)
        return [{"index": i, "score": float(scores[i]), "is_anomaly": labels[i] == -1}
                for i in range(len(features))]

    def detect_anomalies(self, features):
        results = self.predict(features)
        return [r for r in results if r["is_anomaly"]]
