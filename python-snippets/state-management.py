"""
Python code snippet for state management via Dapr
This code demonstrates how to use Dapr's state management capabilities
"""

import requests
import json
from typing import Dict, Any, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Dapr sidecar configuration
DAPR_HTTP_PORT = 3500
DAPR_BASE_URL = f"http://localhost:{DAPR_HTTP_PORT}"

class DaprStateManager:
    def __init__(self, state_store_name: str = "statestore-postgresql"):
        self.state_store_name = state_store_name
    
    def save_state(self, key: str, value: Any, etag: Optional[str] = None) -> bool:
        """
        Save state to Dapr state store
        
        Args:
            key (str): State key
            value (Any): State value (will be JSON serialized)
            etag (str, optional): ETag for conditional updates
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            url = f"{DAPR_BASE_URL}/v1.0/state/{self.state_store_name}"
            
            state_item = {
                "key": key,
                "value": value
            }
            
            # Add etag if provided for concurrency control
            if etag:
                state_item["etag"] = etag
                # Add concurrency and consistency options
                state_item["options"] = {
                    "concurrency": "first-write",
                    "consistency": "strong"
                }
            
            response = requests.post(
                url,
                data=json.dumps([state_item]),
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                logger.info(f"✅ State saved successfully for key: {key}")
                return True
            else:
                logger.error(f"❌ Failed to save state: {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"❌ Error saving state: {str(e)}")
            return False
    
    def get_state(self, key: str) -> Optional[Dict[str, Any]]:
        """
        Get state from Dapr state store
        
        Args:
            key (str): State key
            
        Returns:
            dict: State value if found, None otherwise
        """
        try:
            url = f"{DAPR_BASE_URL}/v1.0/state/{self.state_store_name}/{key}"
            
            response = requests.get(url)
            
            if response.status_code == 200:
                state_data = response.json()
                logger.info(f"✅ State retrieved successfully for key: {key}")
                return state_data
            elif response.status_code == 404:
                logger.info(f"ℹ️  State not found for key: {key}")
                return None
            else:
                logger.error(f"❌ Failed to get state: {response.text}")
                return None
                
        except Exception as e:
            logger.error(f"❌ Error getting state: {str(e)}")
            return None
    
    def delete_state(self, key: str, etag: Optional[str] = None) -> bool:
        """
        Delete state from Dapr state store
        
        Args:
            key (str): State key
            etag (str, optional): ETag for conditional deletion
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            url = f"{DAPR_BASE_URL}/v1.0/state/{self.state_store_name}/{key}"
            
            # Add etag to query params if provided
            if etag:
                url += f"?etag={etag}&concurrency=first-write"
            
            response = requests.delete(url)
            
            if response.status_code == 200 or response.status_code == 204:
                logger.info(f"✅ State deleted successfully for key: {key}")
                return True
            else:
                logger.error(f"❌ Failed to delete state: {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"❌ Error deleting state: {str(e)}")
            return False
    
    def bulk_get_state(self, keys: list) -> Dict[str, Any]:
        """
        Get multiple states from Dapr state store
        
        Args:
            keys (list): List of state keys
            
        Returns:
            dict: Dictionary mapping keys to their values
        """
        try:
            url = f"{DAPR_BASE_URL}/v1.0/state/{self.state_store_name}/bulk"
            
            request_body = {
                "keys": keys,
                "parallelism": 10
            }
            
            response = requests.post(
                url,
                data=json.dumps(request_body),
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                state_data = response.json()
                logger.info(f"✅ Bulk state retrieval successful for {len(keys)} keys")
                return state_data
            else:
                logger.error(f"❌ Failed to bulk get state: {response.text}")
                return {}
                
        except Exception as e:
            logger.error(f"❌ Error bulk getting state: {str(e)}")
            return {}

class TodoStateService:
    def __init__(self):
        self.state_manager = DaprStateManager()
    
    def save_task(self, task_id: str, task_data: Dict[str, Any]) -> bool:
        """Save a task to state store"""
        key = f"task-{task_id}"
        return self.state_manager.save_state(key, task_data)
    
    def get_task(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Get a task from state store"""
        key = f"task-{task_id}"
        return self.state_manager.get_state(key)
    
    def delete_task(self, task_id: str) -> bool:
        """Delete a task from state store"""
        key = f"task-{task_id}"
        return self.state_manager.delete_state(key)
    
    def save_user_preferences(self, user_id: str, preferences: Dict[str, Any]) -> bool:
        """Save user preferences to state store"""
        key = f"user-preferences-{user_id}"
        return self.state_manager.save_state(key, preferences)
    
    def get_user_preferences(self, user_id: str) -> Optional[Dict[str, Any]]:
        """Get user preferences from state store"""
        key = f"user-preferences-{user_id}"
        return self.state_manager.get_state(key)
    
    def save_session_data(self, session_id: str, data: Dict[str, Any]) -> bool:
        """Save session data to state store"""
        key = f"session-{session_id}"
        return self.state_manager.save_state(key, data)
    
    def get_session_data(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Get session data from state store"""
        key = f"session-{session_id}"
        return self.state_manager.get_state(key)

def example_usage():
    """Example usage of the DaprStateManager and TodoStateService"""
    # Initialize the state manager
    state_manager = DaprStateManager()
    
    # Example: Save a task
    task_data = {
        "id": "task-123",
        "title": "Complete Phase 5 setup",
        "description": "Set up advanced features with Dapr and Kafka",
        "due_date": "2023-12-31",
        "priority": "high",
        "status": "pending",
        "tags": ["important", "development"],
        "created_by": "user-456",
        "created_at": "2023-01-01T00:00:00Z"
    }
    
    success = state_manager.save_state("task-task-123", task_data)
    if success:
        print("✅ Task saved to state store")
    else:
        print("❌ Failed to save task")
    
    # Example: Retrieve the task
    retrieved_task = state_manager.get_state("task-task-123")
    if retrieved_task:
        print(f"✅ Retrieved task: {retrieved_task['title']}")
    else:
        print("❌ Task not found")
    
    # Example: Using the TodoStateService
    todo_service = TodoStateService()
    
    # Save user preferences
    user_prefs = {
        "theme": "dark",
        "notifications_enabled": True,
        "language": "en",
        "timezone": "UTC"
    }
    
    prefs_saved = todo_service.save_user_preferences("user-456", user_prefs)
    if prefs_saved:
        print("✅ User preferences saved")
    
    # Retrieve user preferences
    prefs = todo_service.get_user_preferences("user-456")
    if prefs:
        print(f"✅ Retrieved user preferences: {prefs}")

if __name__ == "__main__":
    example_usage()