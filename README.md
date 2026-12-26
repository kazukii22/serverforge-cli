# ServerForge CLI

![CI Tests](https://github.com/kazukii22/serverforge-cli/actions/workflows/ci.yml/badge.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python: 3.10+](https://img.shields.io/badge/Python-3.10+-green.svg)
![Platform: Linux | Windows (WSL)](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20(WSL)-lightgrey.svg)

A lightweight, zero-dependency command-line tool for automating self-hosted and game server provisioning, scheduled backups with retention cleanup, environment diagnostics, and configuration validation.

Built for independent developers, students, and small communities who want reliable server management without bloated dashboards or paid panels.

---

## ✨ Features

* **Zero External Dependencies:** Runs out of the box using Python standard library modules only.
* **Automated Backups & Retention:** Create timestamped `.tar.gz` backups with automatic cleanup of older archives.
* **Config Validation:** Catch JSON syntax errors, invalid port ranges, and unsafe memory settings before launching.
* **Environment Doctor:** Run quick health checks for Python version, free disk space, and port availability.
* **Cross-Platform Ready:** Works seamlessly on Linux and Windows (WSL2 / PowerShell).

---

## 🚀 Installation

### Option 1: Install directly via `pip`
```bash
pip install git+[https://github.com/kazukii22/serverforge-cli.git](https://github.com/kazukii22/serverforge-cli.git)
```

### Option 2: Clone and run from source
```bash
git clone [https://github.com/kazukii22/serverforge-cli.git](https://github.com/kazukii22/serverforge-cli.git)
cd serverforge-cli
pip install -e .
```

---

## 🛠️ Usage

### 1. Initialize a new server config
```bash
serverforge init --name "my-community-server" --port 25565 --memory 4096 --retention 5
```

### 2. Validate your configuration
```bash
serverforge validate --config serverforge.json
```

### 3. Run an automated backup (keeps last 5 backups)
```bash
serverforge backup --source ./server_data --dest ./backups --keep 5
```

### 4. Run environment health checks
```bash
serverforge doctor --port 25565
```

---

## 📂 Example Configuration (`serverforge.json`)

```json
{
  "server_name": "my-community-server",
  "port": 25565,
  "memory_mb": 4096,
  "auto_restart": true,
  "backup_retention": 5
}
```

---

## 🧪 Running Tests

```bash
python3 -m unittest discover -s tests -v
```

---

## 🗺️ Roadmap

- [x] Core CLI commands (`init`, `validate`, `backup`, `doctor`)
- [x] Backup retention cleanup & unit test suite
- [x] GitHub Actions CI across Python 3.10–3.12
- [ ] Auto-restart process supervisor (`serverforge run`)
- [ ] Discord webhook alerts for backup status & crashes
- [ ] Official PyPI package release

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Check the [issues page](https://github.com/kazukii22/serverforge-cli/issues) to get started.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m "Add my-feature"`)
4. Push to the branch (`git push origin feature/my-feature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for details.
