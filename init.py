#!/usr/bin/env python3
import os
import sys
import json
import subprocess

def check_dependencies():
    """Проверка установленных зависимостей"""
    deps = ['python', 'adb', 'git', 'curl']
    for dep in deps:
        result = subprocess.run(['where', dep], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"[✓] {dep} найден")
        else:
            print(f"[✗] {dep} НЕ НАЙДЕН")

def setup_environment():
    """Настройка окружения"""
    os.makedirs("logs", exist_ok=True)
    os.makedirs("payloads", exist_ok=True)
    os.makedirs("backups", exist_ok=True)
    
    with open("config.json", "r") as f:
        config = json.load(f)
    
    print(f"\n[+] WaklX {config['version']} инициализирован")
    print(f"[+] Автор: {config['author']}")
    print(f"[+] Модулей загружено: {len(config['modules'])}")

if __name__ == "__main__":
    print("=== WaklX Инициализация ===\n")
    check_dependencies()
    setup_environment()
    print("\n[✓] Готов к работе")
    os.system("python main.py")
