import requests
from apps.war.models_common import SystemSetting

class AgentService:
    @classmethod
    def get_base_url(cls):
        """Fetch gateway URL from system settings or fallback to default."""
        return SystemSetting.objects.filter(key="gateway_url").first().value or "http://localhost:5000"

    @classmethod
    def get_api_key(cls):
        """Fetch gateway API key from system settings."""
        setting = SystemSetting.objects.filter(key="gateway_key").first()
        return setting.value if setting else ""

    @classmethod
    def call_conversation(cls, payload: dict) -> dict:
        """
        Call the conversation API on the agent server.
        :param payload: dict containing request info
        :return: dict response from agent server
        """
        url = f"{cls.get_base_url().rstrip('/')}/api/agents/conversation"
        headers = {
            "accept": "application/json",
            "Content-Type": "application/json",
        }

        api_key = cls.get_api_key()
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"

        try:
            response = requests.post(url, json=payload, headers=headers, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {
                "error": str(e),
                "status_code": getattr(e.response, "status_code", 500)
            }
