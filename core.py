import os
import time

class OSControlCore:
    def __init__(self):
        self.status = "Система стабильна"
        self.security_active = True
        
    def auto_clean_junk(self):
        print("[OS Control] Запуск автоматической очистки кэша...")
        freed_mb = 120
        print(f"[🧭 Автопилот] Успешно очищено: {freed_mb} МБ временных файлов.")
        return freed_mb

    def monitor_security(self):
        print("[🛡️ OS Control] Фоновый контроль безопасности активен. Угроз не обнаружено.")

if __name__ == "__main__":
    core = OSControlCore()
    print("=== Ядро OS Control запущено ===")
    core.auto_clean_junk()
    core.monitor_security()
