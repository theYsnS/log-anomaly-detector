import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class AlertManager:
    def __init__(self, cooldown_seconds=60):
        self.cooldown = cooldown_seconds
        self._last_alert = {}

    def alert(self, anomaly, channel="console"):
        now = datetime.now().timestamp()
        key = str(anomaly.get("index", 0))
        if key in self._last_alert and now - self._last_alert[key] < self.cooldown:
            return False
        self._last_alert[key] = now
        msg = f"ANOMALY DETECTED: score={anomaly['score']:.3f} at index={anomaly['index']}"
        if channel == "console":
            logger.warning(msg)
            print(f"[ALERT] {msg}")
        return True
