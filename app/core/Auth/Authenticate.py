from app.core.Auth.tokens import decode_access_token,decode_refresh_token,create_access_token



def authenticate(access_token:str,refresh_token:str):

    if access_token:
        try:
            payload = decode_access_token(access_token)
            user_id=payload.get("user_id")
            return user_id, None
        except:
            pass
    
    if refresh_token:
        try:
            payload = decode_refresh_token(refresh_token)
            user_id=payload.get("user_id")
            if user_id:
              new_access_token= create_access_token(user_id)
              return user_id,new_access_token

        except:
            pass
    return None,None


    
