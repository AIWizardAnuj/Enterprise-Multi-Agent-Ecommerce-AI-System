from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()

class Settings(BaseSettings):
    aws_access_key_id: str = ''
    aws_secret_access_key: str = ''
    aws_session_token: str = ''
    aws_region: str = 'us-east-1'
    bedrock_chat_model: str = 'amazon.nova-lite-v1:0'
    bedrock_embed_model: str = 'amazon.titan-embed-text-v2:0'
    pinecone_api_key: str = ''
    pinecone_index: str = 'clio-multi-agent'
    pinecone_cloud: str = 'aws'
    pinecone_region: str = 'us-east-1'
    database_url: str = ''
    langfuse_api_key: str = ''
    langfuse_service_name: str = 'clio-multi-agent'
    langfuse_capture_content: bool = False
    enable_nemo: bool = True
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

settings = Settings()