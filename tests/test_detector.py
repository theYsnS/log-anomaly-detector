import unittest
import numpy as np
from src.detector import AnomalyDetector

class TestDetector(unittest.TestCase):
    def test_train_predict(self):
        det = AnomalyDetector(contamination=0.1)
        features = np.random.rand(100, 4)
        det.train(features)
        results = det.predict(features)
        self.assertEqual(len(results), 100)

    def test_detect_anomalies(self):
        det = AnomalyDetector(contamination=0.1)
        features = np.random.rand(100, 4)
        det.train(features)
        anomalies = det.detect_anomalies(features)
        self.assertIsInstance(anomalies, list)

if __name__ == "__main__": unittest.main()
