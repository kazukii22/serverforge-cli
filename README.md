# serverforge-cli
A lightweight, zero-dependency CLI for automated game server provisioning, backups, and config validation.
# ServerForge CLI

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Python: 3.10+](https://img.shields.io/badge/Python-3.10+-green.svg)
![Platform: Linux | Windows (WSL)](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20(WSL)-lightgrey.svg)

A lightweight, zero-dependency command-line tool for automating self-hosted and game server provisioning, scheduled backups, and real-time configuration validation.

Built for independent developers, students, and small communities who want reliable server management without bloated dashboards or paid panels.

---

## ✨ Features

* **Zero External Dependencies:** Runs out of the box using standard library modules only.
* **Automated Backups:** Create timestamped, compressed `.tar.gz` backups with automatic retention cleanup.
* **Config Validation:** Catch syntax errors, invalid port ranges, and memory misconfigurations before launching your server.
* **Server Initialization:** Scaffold clean directory structures and default `serverforge.json` profiles in seconds.
* **Cross-Platform Ready:** Designed for Linux and Windows (WSL2).

---

## 🚀 Quick Start

### Installation

Clone the repository and run it directly with Python 3.10+:

```bash
git clone [https://github.com/YOUR_USERNAME/serverforge-cli.git](https://github.com/YOUR_USERNAME/serverforge-cli.git)
cd serverforge-cli
