import os
PORT = 3978
class DefaultConfig:
    PORT = 3978

    APP_ID = os.environ.get("MicrosoftAppId", "")
    APP_PASSWORD = os.environ.get("MicrosoftAppPassword", "")

    AZURE_ENDPOINT = os.environ.get(
        "AZURE_LANGUAGE_ENDPOINT"
    )

    AZURE_KEY = os.environ.get(
        "AZURE_LANGUAGE_KEY"
    )