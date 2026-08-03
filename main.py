from core import OSControlCore
from security import SecurityGuard
from p2p import P2PBridge

def main():
    print("========================================")
    print("  ИНИЦИАЛИЗАЦИЯ СИСТЕМЫ OS CONTROL")
    print("========================================")
    
    # 1. Запуск ядра автопилота
    core = OSControlCore()
    core.auto_clean_junk()
    
    # 2. Активация защитного стража
    guard = SecurityGuard()
    guard.verify_file_deletion("important_document.docx")
    
    # 3. Подключение P2P моста
    bridge = P2PBridge()
    bridge.start_node()
    bridge.send_ping()
    
    print("========================================")
    print("  ВСЕ МОДУЛИ УСПЕШНО ЗАПУЩЕНЫ И РАБОТАЮТ")
    print("========================================")

if __name__ == "__main__":
    main()
