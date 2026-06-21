from anthropic import Anthropic
from config.settings import API_KEY

client = Anthropic(
    api_key=API_KEY
)