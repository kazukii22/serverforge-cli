#!/usr/bin/env python3
"""ServerForge CLI — Lightweight, zero-dependency server management tool."""

import argparse
import json
import os
import shutil
import socket
import sys
import tarfile
from datetime import datetime
from pathlib import Path

__version__ = "0.2.0"

DEFAULT_CONFIG = {
    "server_name": "default-server",
    "port": 25565,
    "memory_mb": 4096,
    "auto_restart": True,
    "backup_retention": 5,
}


def cmd_init(args):
    config_path = Path(args.output)
    if config_path.exists() and not args.force:
        print(f"[ERROR] {config_path} already exists. Use --force to overwrite.")
        sys.exit(1)

    config = DEFAULT_CONFIG.copy()
    config["server_name"] = args.name
    config["port"] = args.port
    config["memory_mb"] = args.memory
    config["backup_retention"] = args.retention

    config_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] Created {config_path} for server '{args.name}'.")


def validate_config_data(data: dict) -> list[str]:
    errors = []
    name = data.get("server_name")
    if not isinstance(name, str) or not name.strip():
        errors.append("'server_name' must be a non-empty string.")

    port = data.get("port")
    if not isinstance(port, int) or isinstance(port, bool) or not (1024 <= port <= 65535):
        errors.append("'port' must be an integer between 1024 and 65535.")

    memory = data.get("memory_mb")
    if not isinstance(memory, int) or isinstance(memory, bool) or memory < 512:
        errors.append("'memory_mb' must be an integer >= 512.")

    retention = data.get("backup_retention", 5)
    if not isinstance(retention, int) or isinstance(retention, bool) or retention < 1:
        errors.append("'backup_retention' must be an integer >= 1.")

    return errors


def cmd_validate(args):
    config_path = Path(args.config)
    if not config_path.exists():
        print(f"[ERROR] Configuration file not found: {config_path}")
        sys.exit(1)

    try:
        data = json.loads(config_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"[FAIL] Invalid JSON syntax: {e}")
        sys.exit(1)

    errors = validate_config_data(data)
    if errors:
        print("[FAIL] Configuration validation failed:")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)

    print(f"[OK] {config_path} is valid and ready for deployment.")


def enforce_retention(dest: Path, prefix: str, keep: int) -> list[Path]:
    archives = sorted(
        dest.glob(f"{prefix}*.tar.gz"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    removed = []
    for old_archive in archives[keep:]:
        old_archive.unlink()
        removed.append(old_archive)
    return removed


def cmd_backup(args):
    source = Path(args.source)
    dest = Path(args.dest)

    if not source.exists():
        print(f"[ERROR] Source directory not found: {source}")
        sys.exit(1)

    dest.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    prefix = f"backup_{source.name}_"
    archive_name = dest / f"{prefix}{timestamp}.tar.gz"

    print(f"[INFO] Creating backup archive: {archive_name} ...")
    with tarfile.open(archive_name, "w:gz") as tar:
        tar.add(source, arcname=source.name)

    size_mb = os.path.getsize(archive_name) / (1024 * 1024)
    print(f"[OK] Backup complete ({size_mb:.2f} MB).")

    if args.keep > 0:
        removed = enforce_retention(dest, prefix, args.keep)
        if removed:
            print(f"[INFO] Retention cleanup removed {len(removed)} old backup(s).")


def is_port_free(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(("127.0.0.1", port)) != 0


def cmd_doctor(args):
    print(f"ServerForge Doctor v{__version__}")
    print("-" * 35)
    py_ok = sys.version_info >= (3, 10)
    print(f"[{'OK' if py_ok else 'WARN'}] Python version: {sys.version.split()[0]}")

    disk = shutil.disk_usage(".")
    free_gb = disk.free / (1024 ** 3)
    print(f"[{'OK' if free_gb >= 2 else 'WARN'}] Free disk space: {free_gb:.2f} GB")

    port_free = is_port_free(args.port)
    print(f"[{'OK' if port_free else 'WARN'}] Port {args.port}: {'available' if port_free else 'in use'}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="serverforge",
        description="Lightweight, zero-dependency CLI for self-hosted and game server management.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_init = subparsers.add_parser("init", help="Initialize a new serverforge.json config")
    p_init.add_argument("--name", default="default-server", help="Server name")
    p_init.add_argument("--port", type=int, default=25565, help="Server port")
    p_init.add_argument("--memory", type=int, default=4096, help="Memory limit in MB")
    p_init.add_argument("--retention", type=int, default=5, help="Number of backups to keep")
    p_init.add_argument("--output", default="serverforge.json", help="Output config path")
    p_init.add_argument("--force", action="store_true", help="Overwrite existing config")
    p_init.set_defaults(func=cmd_init)

    p_val = subparsers.add_parser("validate", help="Validate a serverforge.json config")
    p_val.add_argument("--config", default="serverforge.json", help="Path to config file")
    p_val.set_defaults(func=cmd_validate)

    p_bak = subparsers.add_parser("backup", help="Create a compressed backup archive")
    p_bak.add_argument("--source", required=True, help="Source directory to back up")
    p_bak.add_argument("--dest", default="./backups", help="Destination folder for backups")
    p_bak.add_argument("--keep", type=int, default=5, help="Backups to keep (0 disables cleanup)")
    p_bak.set_defaults(func=cmd_backup)

    p_doc = subparsers.add_parser("doctor", help="Run environment health checks")
    p_doc.add_argument("--port", type=int, default=25565, help="Port to check availability")
    p_doc.set_defaults(func=cmd_doctor)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
