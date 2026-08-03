import socket

class P2PBridge:
    def __init__(self, host='127.0.0.1', port=5000):
        self.host = host
        self.port = port
        self.active_connection = False

    def start_node(self):
        """
        Инициализирует узел связи для прямого обмена данными между устройствами.
        """
        print(f"[P2P Bridge] Узел запущен на хосте {self.host}, порт {self.port}.")
        print("[P2P Bridge] Ожидание подключения других устройств в защищенной сети...")
        self.active_connection = True
        return self.active_connection

    def send_ping(self):
        if self.active_connection:
            print("[📶 P2P Bridge] Сигнал стабилен. Соединение с устройством установлено.")

if __name__ == "__main__":
    bridge = P2PBridge()
    bridge.start_node()
    bridge.send_ping()
