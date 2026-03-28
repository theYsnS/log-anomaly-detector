import re
from datetime import datetime

SYSLOG_PATTERN = r"^(\w+\s+\d+\s+\d+:\d+:\d+)\s+(\S+)\s+(\S+?)(?:\[\d+\])?\s*:\s*(.+)$"

class LogParser:
    def parse_line(self, line, fmt="syslog"):
        if fmt == "syslog":
            m = re.match(SYSLOG_PATTERN, line.strip())
            if m:
                return {"timestamp": m.group(1), "host": m.group(2), "service": m.group(3), "message": m.group(4),
                        "severity": self._detect_severity(m.group(4))}
        return {"timestamp": "", "host": "", "service": "", "message": line.strip(), "severity": "info"}

    def parse_file(self, path, fmt="syslog"):
        entries = []
        with open(path) as f:
            for line in f:
                if line.strip():
                    entries.append(self.parse_line(line, fmt))
        return entries

    def _detect_severity(self, msg):
        msg_lower = msg.lower()
        if any(w in msg_lower for w in ["error", "fail", "critical"]): return "error"
        if any(w in msg_lower for w in ["warn", "timeout"]): return "warning"
        return "info"
