from django.core.management.utils import get_random_secret_key

CONFIG_STRING = f"""
# ============================
# Configurações Django Básicas
# ============================
SECRET_KEY={get_random_secret_key()}
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost,0.0.0.0
CSRF_TRUSTED_ORIGINS=http://localhost:8000,http://127.0.0.1:8000
BUILD_ENV=local

# ============================
# Configurações SUAP
# ============================
SUAP_CLIENT_ID=seu_suap_client_id
SUAP_CLIENT_SECRET=seu_suap_client_secret
SUAP_REDIRECT_URI=http://localhost:8000/accounts/suap/login/callback/
SUAP_BASE_URL=https://suap.ifrn.edu.br

# ============================
# Configurações Google OAuth
# ============================
GOOGLE_CLIENT_ID=seu_google_client_id
GOOGLE_CLIENT_SECRET=seu_google_client_secret
GOOGLE_REDIRECT_URI=http://localhost:8000/accounts/google/login/callback/
""".strip()

# Writing our configuration file to '.env'
with open(".env", "w", encoding="utf-8") as env:
    env.write(CONFIG_STRING)
    print("\nSua.env foi gerada com sucesso!\n")
