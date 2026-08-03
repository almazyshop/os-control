class SecurityGuard:
    def __init__(self):
        self.protected_extensions = ['.docx', '.xlsx', '.wallet', '.key', '.pdf']
        
    def verify_file_deletion(self, filename):
        """
        Проверяет файл перед удалением. Если он важный — кидает предупреждение.
        """
        for ext in self.protected_extensions:
            if filename.endswith(ext):
                print(f"[⚠️ ВНИМАНИЕ] Файл '{filename}' защищен. Требуется подтверждение владельца!")
                return False
        
        print(f"[✔] Файл '{filename}' помечен как временный. Безопасно для очистки.")
        return True

if __name__ == "__main__":
    guard = SecurityGuard()
    # Тестовая проверка файлов
    guard.verify_file_deletion(" отчет_по_работе.docx")
    guard.verify_file_deletion("temp_cache_log.tmp")
