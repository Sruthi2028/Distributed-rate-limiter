from redis_client import redis_client
from config import RATE_LIMIT, WINDOW

def is_allowed(user):
    key = f"rate_limit:{user}"

    current = redis_client.get(key)

    if current is None:
        redis_client.set(key, 1, ex=WINDOW)
        return True

    if int(current) < RATE_LIMIT:
        redis_client.incr(key)
        return True

    return False