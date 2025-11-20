import jwt
from datetime import datetime, timedelta
from flask import current_app

def encode_token(user_id):
    payload = {
        'exp': datetime.utcnow() + timedelta(days=1),
        'iat': datetime.utcnow(),
        'sub': str(user_id)  # ✅ Convert to string
    }
    return jwt.encode(payload, current_app.config['JWT_SECRET'], algorithm='HS256')

def decode_token(token):
    try:
        payload = jwt.decode(token, current_app.config['JWT_SECRET'], algorithms=['HS256'])
        return int(payload['sub'])  # ✅ Convert back to int
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None