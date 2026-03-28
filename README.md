# AI Log Anomaly Detector

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3+-orange.svg)](https://scikit-learn.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

ML-powered anomaly detection in system and application logs for SIEM integration. Combines Isolation Forest for point anomalies with LSTM autoencoder for sequence anomalies.

## Features

- **Multi-format Parsing**: Syslog, Apache, nginx, JSON log formats
- **Isolation Forest**: Point anomaly detection for individual events
- **LSTM Autoencoder**: Sequence anomaly detection for patterns
- **TF-IDF Features**: Log message vectorization
- **Real-time Monitoring**: Stream processing with sliding windows
- **Alert System**: Configurable webhooks (Slack/Teams)
- **Dashboard**: Flask-based visualization

## Installation

```bash
git clone https://github.com/theYsnS/log-anomaly-detector.git
cd log-anomaly-detector
pip install -r requirements.txt
```

## Usage

```bash
python main.py --mode train --log-source data/sample_logs.txt
python main.py --mode monitor --log-source /var/log/syslog
python main.py --mode dashboard --port 5000
```

## License

MIT License - see [LICENSE](LICENSE) for details.