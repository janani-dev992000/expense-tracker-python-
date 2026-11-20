from expense_tracker.utils.jwt import (
    create_access_token,
    verify_access_token
)

token = create_access_token(user_id=1)

print("Generated Token:", token)

payload = verify_access_token(token)

print("Decoded Payload:", payload)