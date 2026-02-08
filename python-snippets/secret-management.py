"""
Python code snippet for interacting with Dapr secrets
This code demonstrates how to use Dapr's secret management capabilities
"""

import requests
import json
from typing import Dict, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Dapr sidecar configuration
DAPR_HTTP_PORT = 3500
DAPR_BASE_URL = f"http://localhost:{DAPR_HTTP_PORT}"

class DaprSecretManager:
    def __init__(self, secret_store_name: str = "secrets-kubernetes"):
        self.secret_store_name = secret_store_name
    
    def get_secret(self, key: str, metadata: Optional[Dict[str, str]] = None) -> Optional[Dict[str, str]]:
        """
        Get a secret from Dapr secret store
        
        Args:
            key (str): Secret key
            metadata (dict, optional): Additional metadata for the request
            
        Returns:
            dict: Secret values if found, None otherwise
        """
        try:
            url = f"{DAPR_BASE_URL}/v1.0/secrets/{self.secret_store_name}/{key}"
            
            # Add metadata as query parameters if provided
            if metadata:
                query_params = "&".join([f"{k}={v}" for k, v in metadata.items()])
                url += f"?{query_params}"
            
            response = requests.get(url)
            
            if response.status_code == 200:
                secret_data = response.json()
                logger.info(f"✅ Secret retrieved successfully for key: {key}")
                return secret_data
            elif response.status_code == 404:
                logger.info(f"ℹ️  Secret not found for key: {key}")
                return None
            else:
                logger.error(f"❌ Failed to get secret: {response.text}")
                return None
                
        except Exception as e:
            logger.error(f"❌ Error getting secret: {str(e)}")
            return None
    
    def bulk_get_secrets(self, metadata: Optional[Dict[str, str]] = None) -> Dict[str, Dict[str, str]]:
        """
        Get all secrets from Dapr secret store
        
        Args:
            metadata (dict, optional): Additional metadata for the request
            
        Returns:
            dict: Dictionary mapping secret keys to their values
        """
        try:
            url = f"{DAPR_BASE_URL}/v1.0/secrets/{self.secret_store_name}/bulk"
            
            # Add metadata as query parameters if provided
            if metadata:
                query_params = "&".join([f"{k}={v}" for k, v in metadata.items()])
                url += f"?{query_params}"
            
            response = requests.get(url)
            
            if response.status_code == 200:
                secrets_data = response.json()
                logger.info(f"✅ Bulk secrets retrieval successful")
                return secrets_data
            else:
                logger.error(f"❌ Failed to bulk get secrets: {response.text}")
                return {}
                
        except Exception as e:
            logger.error(f"❌ Error bulk getting secrets: {str(e)}")
            return {}

def example_usage():
    """Example usage of the DaprSecretManager"""
    # Initialize the secret manager
    secret_manager = DaprSecretManager()
    
    # Example: Get a database connection string secret
    db_secret = secret_manager.get_secret("postgresql-secret", {"key": "connection-string"})
    if db_secret:
        print(f"✅ Retrieved database secret")
        # Note: In real applications, be careful about logging sensitive data
        # print(f"Database connection string: {db_secret}")
    else:
        print("❌ Database secret not found")
    
    # Example: Get a Kafka configuration secret
    kafka_secret = secret_manager.get_secret("kafka-config", {"key": "brokers"})
    if kafka_secret:
        print(f"✅ Retrieved Kafka secret")
    else:
        print("❌ Kafka secret not found")
    
    # Example: Get all secrets (be cautious with this in production)
    all_secrets = secret_manager.bulk_get_secrets()
    if all_secrets:
        print(f"✅ Retrieved {len(all_secrets)} secrets in total")
    else:
        print("❌ No secrets found or error retrieving secrets")

if __name__ == "__main__":
    example_usage()