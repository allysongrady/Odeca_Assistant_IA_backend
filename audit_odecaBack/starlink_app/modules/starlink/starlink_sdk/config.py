# import os
# from dotenv import load_dotenv

# load_dotenv()

# CLIENT_ID = os.getenv("STARLINK_CLIENT_ID")
# CLIENT_SECRET = os.getenv("STARLINK_CLIENT_SECRET")
# TOKEN_URL = os.getenv("STARLINK_TOKEN_URL", "https://starlink.com/api/auth/connect/token")
# API_BASE = os.getenv("STARLINK_API_BASE", "https://starlink.com/api").rstrip("/")

#=========================================================
STARLINK_CLIENT_ID="ea3b9a70-4052-4cbf-a318-f9939e8b2ab2"
STARLINK_CLIENT_SECRET="N8f$Qx2mL9!pT4rV7zKc@6HyD#WgJ5bS3uY*Ew1Fh0RkM8q"
STARLINK_TOKEN_URL="https://starlink.com/api/auth/connect/token"
STARLINK_API_BASE="https://starlink.com/api"

CLIENT_ID=STARLINK_CLIENT_ID
CLIENT_SECRET=STARLINK_CLIENT_SECRET
TOKEN_URL=STARLINK_TOKEN_URL
API_BASE=STARLINK_API_BASE
#====================================================

def validate_env() -> None:
    missing = []
    if not CLIENT_ID:
        missing.append("STARLINK_CLIENT_ID")
    if not CLIENT_SECRET:
        missing.append("STARLINK_CLIENT_SECRET")
    if missing:
        raise SystemExit(f"❌ Variables .env manquantes: {', '.join(missing)}")
