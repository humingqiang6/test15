import redis

# Connect to Redis server (assumes default localhost:6379)
r = redis.Redis()

# Set a key-value pair
key = "my_key"
value = "my_value"
r.set(key, value)

print(f"Set {key} = {value}")