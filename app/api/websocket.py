from fastapi import WebSocket,WebSocketDisconnect, APIRouter,Depends
from typing import Dict
from app.core.Auth.tokens import access_tocken_secret,algorithmss
from app.database.get_db import Async_SessionLocal
from app.models.user import user
from jose import jwt, JWTError
from sqlalchemy import select


active_connections:Dict[str, WebSocket]={}

routerWebsocket=APIRouter()

async def brodcast_online_users():
    users=list(active_connections.keys())
    for connection in active_connections.values():
        await connection.send_json({"type":"online_users","users":users})


@routerWebsocket.websocket("/ws")
async def websocket_endpoint(websocket:WebSocket):
    token = websocket.cookies.get("access_token")
    print("tokensss="+token)
    if not token:
        await websocket.close()
        return

    try:
        payload = jwt.decode(token, access_tocken_secret, algorithms=[algorithmss])
        user_id = payload.get("user_id")
    except:
        await websocket.close()
        return
     # DB session MUST be short-lived
    async with Async_SessionLocal() as db:
        result = await db.execute(
            select(user).where(user.id == user_id)
        )
    record = result.scalars().first()
    
    if record:
        await websocket.accept()
        active_connections[record.email]=websocket
        await brodcast_online_users()


        try:
            while True:
                data= await websocket.receive_json()
                print("nnnecived Messge="+data["text"])
                if data["type"]=="message":
                    print("rtecived Messge="+data["text"])
                    target=active_connections.get(data["to"])
                    if not target:
                        continue
                    await target.send_json({
                        "type":"message",
                        "from":record.email,
                        "text":data["text"]
                    })
 
                    
        except WebSocketDisconnect:
            del active_connections[record.email]
            await brodcast_online_users()










    

