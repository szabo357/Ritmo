# ws_manager.py
# Gestor de conexiones WebSocket para el conteo de usuarios en tiempo real.

from typing import List
from fastapi import WebSocket

class ConnectionManager:
    """
    Gestiona las conexiones WebSocket activas.
    Vive solo en la memoria del servidor.
    """
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        """Acepta y almacena una nueva conexión."""
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        """Elimina una conexión de la lista de activas."""
        self.active_connections.remove(websocket)

    def get_active_connections_count(self) -> int:
        """Devuelve el número total de conexiones activas."""
        return len(self.active_connections)

# Creamos una instancia única del gestor que será importada en otros módulos.
manager = ConnectionManager()