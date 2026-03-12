import time
from redis_client import redis_client

WINDOW = 10
LIMIT = 5

def allow_request(user):

    key = f"sliding:{user}"
    now = time.time()

    redis_client.zadd(key, {now: now})

    redis_client.zremrangebyscore(key, 0, now - WINDOW)

    count = redis_client.zcard(key)

    redis_client.expire(key, WINDOW)

    return count <= LIMIT