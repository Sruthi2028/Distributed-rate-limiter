from rate_limiter import is_allowed
import time

user = "user1"

for i in range(10):
    if is_allowed(user):
        print("Request allowed")
    else:
        print("Rate limit exceeded")

    time.sleep(1)