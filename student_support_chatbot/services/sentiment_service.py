from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

class SentimentService:

    def __init__(self, endpoint, key):
        self.client = TextAnalyticsClient(
            endpoint=endpoint,
            credential=AzureKeyCredential(key)
        )

    def analyze(self, text):

        result = self.client.analyze_sentiment(
            documents=[text]
        )[0]

        return result.sentiment