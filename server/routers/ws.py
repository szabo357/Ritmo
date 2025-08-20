# Endpoint para las conexiones WebSocket.

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from ws_manager import manager

router = APIRouter()

@router.websocket("/ws/connect")
async def websocket_endpoint(websocket: WebSocket):
    """
    Maneja las conexiones WebSocket entrantes.
    Registra un cliente cuando se conecta y lo elimina cuando se desconecta.
    """
    await manager.connect(websocket)
    try:
        while True:
            # Mantenemos la conexión viva esperando datos.
            # En esta implementación, no necesitamos procesar mensajes entrantes.
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)