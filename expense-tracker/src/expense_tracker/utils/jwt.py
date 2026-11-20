from datetime import datetime,timedelta,timezone
import jwt
from expense_tracker.core.config import settings
# from expense_tracker.utils.jwt import create_access_token
from expense_tracker.models.refresh_token import RefreshToken
from expense_tracker.utils.refresh_token import generate_refresh_token ,hash_refresh_token
def create_access_token(user_id:int) ->str:
    expire =datetime.now(timezone.utc) + timedelta(minutes= settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    payload = {
        "sub" :str(user_id),
        "exp" : expire
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm= settings.JWT_ALGORITHM
    )

    return token

def verify_access_token(token:str) -> dict:
    payload = jwt.decode(
        token,
        settings.JWT_SECRET_KEY,
        algorithms=[settings.JWT_ALGORITHM]
    )

    return payload

# What is Refresh Token Rotation?
# Refresh Token Rotation means whenever a client uses an existing refresh token, the server:
# 1. Validates the old refresh token.
# 2. Generates a new access token.
# 3. Generates a new refresh token.
# 4. Revokes the old refresh token.
# 5. Stores the new refresh token hash in PostgreSQL.
# 6. Returns both new tokens to the client.

async def rotate_refresh_token(self, refresh_token: str):

    # 1. Validate the existing refresh token
    db_token = await self.refresh_access_token(refresh_token)

    try:
        # 2. Revoke the old refresh token
        db_token.revoked_at = datetime.now(timezone.utc)

        # 3. Generate a new access token
        access_token = create_access_token(
            user_id=db_token.user_id
        )

        # 4. Generate a new refresh token
        new_refresh_token = generate_refresh_token()

        # 5. Hash the new refresh token
        new_token_hash = hash_refresh_token(
            new_refresh_token
        )

        # 6. Calculate new expiration
        expires_at = datetime.now(timezone.utc) + timedelta(
            days=settings.REFRESH_TOKEN_EXPIRE_DAYS
        )

        # 7. Store the new refresh token
        new_db_token = RefreshToken(
            user_id=db_token.user_id,
            token_hash=new_token_hash,
            expires_at=expires_at
        )

        self.db.add(new_db_token)

        # 8. Commit both changes together
        await self.db.commit()

        return {
            "access_token": access_token,
            "refresh_token": new_refresh_token,
            "token_type": "bearer"
        }

    except Exception:
        await self.db.rollback()
        raise