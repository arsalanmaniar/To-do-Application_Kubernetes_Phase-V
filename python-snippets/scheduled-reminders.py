"""
Python code snippet for scheduled reminders using Dapr Jobs API
This code demonstrates how to schedule and manage reminders using Dapr's cron binding
"""

import requests
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Dapr sidecar configuration
DAPR_HTTP_PORT = 3500
DAPR_BASE_URL = f"http://localhost:{DAPR_HTTP_PORT}"

class ReminderScheduler:
    def __init__(self):
        self.reminders = []
    
    def schedule_reminder(self, task_id: str, due_date: str, user_id: str, message: str) -> bool:
        """
        Schedule a reminder for a specific task
        
        Args:
            task_id (str): ID of the task
            due_date (str): ISO format date string when the reminder should trigger
            user_id (str): ID of the user who owns the task
            message (str): Reminder message
            
        Returns:
            bool: True if scheduling was successful, False otherwise
        """
        try:
            # Calculate delay until the reminder should trigger
            due_datetime = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
            current_datetime = datetime.now(due_datetime.tzinfo)
            delay_seconds = int((due_datetime - current_datetime).total_seconds())
            
            if delay_seconds <= 0:
                logger.warning(f"Reminder for task {task_id} is in the past")
                return False
            
            # Create reminder data
            reminder_data = {
                "task_id": task_id,
                "user_id": user_id,
                "message": message,
                "scheduled_time": due_date,
                "triggered": False
            }
            
            # Store reminder in Dapr state store
            state_url = f"{DAPR_BASE_URL}/v1.0/state/statestore-postgresql"
            state_key = f"reminder-{task_id}"
            
            state_item = {
                "key": state_key,
                "value": reminder_data
            }
            
            response = requests.post(
                state_url,
                data=json.dumps([state_item]),
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                logger.info(f"✅ Reminder scheduled for task {task_id} at {due_date}")
                
                # Also publish an event about the scheduled reminder
                self._publish_reminder_scheduled_event(task_id, due_date, user_id, message)
                
                return True
            else:
                logger.error(f"❌ Failed to store reminder in state: {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"❌ Error scheduling reminder: {str(e)}")
            return False
    
    def _publish_reminder_scheduled_event(self, task_id: str, due_date: str, user_id: str, message: str):
        """Publish an event indicating a reminder has been scheduled"""
        event_payload = {
            "event_type": "reminder.scheduled",
            "data": {
                "task_id": task_id,
                "user_id": user_id,
                "message": message,
                "scheduled_time": due_date
            },
            "timestamp": datetime.now().isoformat()
        }
        
        pubsub_url = f"{DAPR_BASE_URL}/v1.0/publish/pubsub-kafka/todo-events"
        
        try:
            response = requests.post(
                pubsub_url,
                data=json.dumps(event_payload),
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code != 200:
                logger.error(f"Failed to publish reminder scheduled event: {response.text}")
        except Exception as e:
            logger.error(f"Error publishing reminder scheduled event: {str(e)}")
    
    def check_and_trigger_reminders(self):
        """
        Check for reminders that should be triggered and send notifications
        This method would typically be called by a cron job
        """
        try:
            # Query all reminders from state store
            state_url = f"{DAPR_BASE_URL}/v1.0/state/statestore-postgresql"
            
            # In a real implementation, you'd query for reminders that are due
            # For this example, we'll simulate checking
            
            logger.info("Checking for due reminders...")
            
            # Simulate finding due reminders
            due_reminders = self._find_due_reminders()
            
            for reminder in due_reminders:
                if not reminder.get('triggered'):
                    self._trigger_reminder(reminder)
                    
        except Exception as e:
            logger.error(f"Error checking reminders: {str(e)}")
    
    def _find_due_reminders(self) -> List[Dict]:
        """
        Find reminders that are due to be triggered
        In a real implementation, this would query the state store for due reminders
        """
        # This is a simplified simulation
        # In reality, you'd query your state store for reminders where:
        # scheduled_time <= current_time AND triggered == false
        return []  # Placeholder - would return actual due reminders
    
    def _trigger_reminder(self, reminder: Dict):
        """Trigger a reminder by sending notification and updating state"""
        try:
            task_id = reminder['task_id']
            user_id = reminder['user_id']
            message = reminder['message']
            
            logger.info(f"Triggering reminder for task {task_id} to user {user_id}: {message}")
            
            # Update reminder state to mark as triggered
            reminder['triggered'] = True
            reminder['triggered_time'] = datetime.now().isoformat()
            
            state_url = f"{DAPR_BASE_URL}/v1.0/state/statestore-postgresql"
            state_key = f"reminder-{task_id}"
            
            state_item = {
                "key": state_key,
                "value": reminder
            }
            
            response = requests.post(
                state_url,
                data=json.dumps([state_item]),
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                # Publish reminder triggered event
                self._publish_reminder_triggered_event(task_id, user_id, message)
                logger.info(f"✅ Reminder triggered and marked for task {task_id}")
            else:
                logger.error(f"Failed to update reminder state: {response.text}")
                
        except Exception as e:
            logger.error(f"Error triggering reminder: {str(e)}")
    
    def _publish_reminder_triggered_event(self, task_id: str, user_id: str, message: str):
        """Publish an event indicating a reminder has been triggered"""
        event_payload = {
            "event_type": "reminder.triggered",
            "data": {
                "task_id": task_id,
                "user_id": user_id,
                "message": message,
                "triggered_time": datetime.now().isoformat()
            },
            "timestamp": datetime.now().isoformat()
        }
        
        pubsub_url = f"{DAPR_BASE_URL}/v1.0/publish/pubsub-kafka/todo-events"
        
        try:
            response = requests.post(
                pubsub_url,
                data=json.dumps(event_payload),
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code != 200:
                logger.error(f"Failed to publish reminder triggered event: {response.text}")
        except Exception as e:
            logger.error(f"Error publishing reminder triggered event: {str(e)}")

def example_usage():
    """Example usage of the ReminderScheduler"""
    scheduler = ReminderScheduler()
    
    # Schedule a reminder
    success = scheduler.schedule_reminder(
        task_id="task-123",
        due_date=(datetime.now() + timedelta(minutes=1)).isoformat(),
        user_id="user-456",
        message="Don't forget to complete Phase 5 setup!"
    )
    
    if success:
        print("✅ Reminder scheduled successfully!")
    else:
        print("❌ Failed to schedule reminder")
    
    # Check and trigger reminders (would normally be called by cron)
    scheduler.check_and_trigger_reminders()

if __name__ == "__main__":
    example_usage()