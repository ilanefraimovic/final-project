from redis.asyncio import Redis

redis = Redis(host="localhost", port=6379, db=0)

BLACKLIST_PREFIX = "jwt_blacklist:"

async def add_to_blacklist(jti: str, expires_in: int):
    """Store token JTI with expiration."""
    await redis.set(f"{BLACKLIST_PREFIX}{jti}", 1, ex=expires_in)

async def is_blacklisted(jti: str) -> bool:
    """Check if a token JTI is blacklisted."""
    return await redis.exists(f"{BLACKLIST_PREFIX}{jti}") == 1
