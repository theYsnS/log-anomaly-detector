import numpy as np
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer

class FeatureExtractor:
    def __init__(self, window_size=100):
        self.window_size = window_size
        self.vectorizer = TfidfVectorizer(max_features=500)

    def extract_statistical(self, entries):
        if not entries: return {}
        severities = Counter(e.get("severity", "info") for e in entries)
        services = Counter(e.get("service", "") for e in entries)
        return {
            "total_events": len(entries),
            "error_rate": severities.get("error", 0) / len(entries),
            "warning_rate": severities.get("warning", 0) / len(entries),
            "unique_services": len(services),
            "top_services": services.most_common(5),
        }

    def vectorize_messages(self, entries):
        messages = [e.get("message", "") for e in entries]
        if not messages: return np.array([])
        return self.vectorizer.fit_transform(messages).toarray()

    def sliding_window_features(self, entries):
        features = []
        for i in range(0, len(entries), self.window_size // 2):
            window = entries[i:i + self.window_size]
            if len(window) < 10: continue
            stats = self.extract_statistical(window)
            features.append([stats["error_rate"], stats["warning_rate"], stats["unique_services"], stats["total_events"]])
        return np.array(features) if features else np.array([])
