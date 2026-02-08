"""
Python code snippet for consuming events from Kafka via Dapr
This code demonstrates how to consume events from Kafka using Dapr's pub/sub capabilities
"""

from flask import Flask, request, jsonify
import json
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

@app.route('/dapr/subscribe', methods=['GET'])
def subscribe():
    """
    Dapr subscription endpoint to define which topics this service wants to subscribe to
    """
    subscriptions = [
        {
            "pubsubname": "pubsub-kafka",
            "topic": "todo-events",
            "route": "/events/todo"
        }
    ]
    return jsonify(subscriptions)

@app.route('/events/todo', methods=['POST'])
def handle_todo_events():
    """
    Handle incoming todo events from Kafka
    """
    try:
        # Parse the incoming event
        event_data = request.get_json()
        
        # Extract event details
        event_type = event_data.get('event_type')
        data = event_data.get('data', {})
        timestamp = event_data.get('timestamp')
        
        logger.info(f"Received event: {event_type} at {timestamp}")
        
        # Process the event based on its type
        if event_type == "task.created":
            handle_task_created(data)
        elif event_type == "task.updated":
            handle_task_updated(data)
        elif event_type == "task.completed":
            handle_task_completed(data)
        elif event_type == "task.deleted":
            handle_task_deleted(data)
        elif event_type == "recurring.task.created":
            handle_recurring_task_created(data)
        elif event_type == "reminder.triggered":
            handle_reminder_triggered(data)
        else:
            logger.warning(f"Unknown event type: {event_type}")
        
        # Return success response to acknowledge receipt
        return jsonify({"status": "success"}), 200
        
    except Exception as e:
        logger.error(f"Error processing event: {str(e)}")
        return jsonify({"error": str(e)}), 500

def handle_task_created(data):
    """Handle task created event"""
    logger.info(f"Processing task created: {data.get('id')} - {data.get('title')}")
    # Add your business logic here
    # For example: update database, send notifications, etc.

def handle_task_updated(data):
    """Handle task updated event"""
    logger.info(f"Processing task updated: {data.get('id')}")
    # Add your business logic here

def handle_task_completed(data):
    """Handle task completed event"""
    logger.info(f"Processing task completed: {data.get('id')}")
    # Add your business logic here

def handle_task_deleted(data):
    """Handle task deleted event"""
    logger.info(f"Processing task deleted: {data.get('id')}")
    # Add your business logic here

def handle_recurring_task_created(data):
    """Handle recurring task created event"""
    logger.info(f"Processing recurring task created: {data.get('id')}")
    # Add your business logic here

def handle_reminder_triggered(data):
    """Handle reminder triggered event"""
    logger.info(f"Processing reminder triggered: {data.get('task_id')}")
    # Add your business logic here

if __name__ == '__main__':
    # Run the Flask app on the default Dapr sidecar port
    app.run(host='0.0.0.0', port=8000)