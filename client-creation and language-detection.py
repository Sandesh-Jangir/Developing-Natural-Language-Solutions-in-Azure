from keyfetch import getKey
from azure.core.credentials import AzureKeyCredential
from azure.ai.textanalytics import TextAnalyticsClient

API_KEY = getKey() # Fetching The FOUNDRY TOOLS API KEY 

# Create client using endpoint and key
credential = AzureKeyCredential(API_KEY)
client = TextAnalyticsClient(endpoint="https://sandesh-foundry-01.services.ai.azure.com/", 
                             credential=credential)

text = input("Enter Text To Detect : ")

result = client.detect_language([text]) # Detect Language Requires Documents in a form of lists to Iterate upon.

print(result)