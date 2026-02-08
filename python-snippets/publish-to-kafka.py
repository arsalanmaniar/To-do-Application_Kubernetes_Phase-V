"""
Python code snippet for publishing events to Kafka via Dapr
This code demonstrates how to publish events to Kafka using Dapr's pub/sub capabilities
"""

import requests
import json
from typing import Dict, Any

# Dapr sidecar configuration
DAPR_HTTP_PORT = 3500
DAPR_GRPC_PORT = 50001
DAPR_BASE_URL = f"http://localhost:{DAPR_HTTP_PORT}"

def publish_todo_event(event_type: str, data: Dict[Any, Any]) -> None:
    """
    Publish a todo event to Kafka via Dapr
    
    Args:
        event_type (str): Type of the event (e.g., 'task.created', 'task.updated', 'task.deleted')
        data (dict): Event payload data
    """
    # Prepare the event payload
    event_payload = {
        "event_type": event_type,
        "data": data,
        "timestamp": "2023-01-01T00:00:00Z"  # In practice, use datetime.now().isoformat()
    }
    
    # Define the pub/sub component name (should match the Dapr component configuration)
    pubsub_name = "pubsub-kafka"
    
    # Define the topic name
    topic_name = "todo-events"
    
    # Construct the URL for Dapr's publish endpoint
    url = f"{DAPR_BASE_URL}/v1.0/publish/{pubsub_name}/{topic_name}"
    
    # Set headers
    headers = {
        "Content-Type": "application/json",
        "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01"
    }
    
    try:
        # Publish the event
        response = requests.post(
            url,
            data=json.dumps(event_payload),
            headers=headers
        )
        
        if response.status_code == 200:
            print(f"✅ Successfully published event '{event_type}' to topic '{topic_name}'")
        else:
            print(f"❌ Failed to publish event. Status code: {response.status_code}, Response: {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Error publishing event: {str(e)}")

def example_usage():
    """Example usage of the publish_todo_event function"""
    
    # Example: Publish a task created event
    task_data = {
        "id": "task-123",
        "title": "Complete Phase 5 setup",
        "description": "Set up advanced features with Dapr and Kafka",
        "due_date": "2023-12-31",
        "priority": "high",
        "tags": ["important", "development"],
        "created_by": "user-456"
    }
    
    publish_todo_event("task.created", task_data)
    
    # Example: Publish a task updated event
    updated_task_data = {
        "id": "task-123",
        "title": "Complete Phase 5 setup with monitoring",
        "status": "in-progress",
        "updated_by": "user-456"
    }
    
    publish_todo_event("task.updated", updated_task_data)
    
    # Example: Publish a recurring task event
    recurring_task_data = {
        "id": "recurring-task-789",
        "title": "Weekly team sync",
        "description": "Weekly team synchronization meeting",
        "recurrence_pattern": "weekly",
        "next_occurrence": "2023-12-25T10:00:00Z",
        "assigned_to": ["user-1", "user-2"]
    }
    
    publish_todo_event("recurring.task.created", recurring_task_data)

if __name__ == "__main__":
    example_usage()