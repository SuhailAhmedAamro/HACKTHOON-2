# Phase V: Kafka Event Schemas

## Overview
Event-driven architecture using Kafka/Redpanda for asynchronous communication between services.

## Event Types

### 1. todo.created
**Published when**: A new todo is created
```json
{
  "eventId": "uuid",
  "eventType": "todo.created",
  "timestamp": "2025-12-25T10:00:00Z",
  "version": "1.0",
  "source": "todo-service",
  "payload": {
    "todoId": "uuid",
    "userId": "uuid",
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": false,
    "createdAt": "2025-12-25T10:00:00Z"
  }
}
```

### 2. todo.updated
**Published when**: A todo is modified
```json
{
  "eventId": "uuid",
  "eventType": "todo.updated",
  "timestamp": "2025-12-25T11:00:00Z",
  "version": "1.0",
  "source": "todo-service",
  "payload": {
    "todoId": "uuid",
    "userId": "uuid",
    "changes": {
      "title": "Buy groceries and cook dinner",
      "description": "Updated description"
    },
    "updatedAt": "2025-12-25T11:00:00Z"
  }
}
```

### 3. todo.completed
**Published when**: A todo is marked as complete
```json
{
  "eventId": "uuid",
  "eventType": "todo.completed",
  "timestamp": "2025-12-25T12:00:00Z",
  "version": "1.0",
  "source": "todo-service",
  "payload": {
    "todoId": "uuid",
    "userId": "uuid",
    "completedAt": "2025-12-25T12:00:00Z"
  }
}
```

### 4. todo.deleted
**Published when**: A todo is removed
```json
{
  "eventId": "uuid",
  "eventType": "todo.deleted",
  "timestamp": "2025-12-25T13:00:00Z",
  "version": "1.0",
  "source": "todo-service",
  "payload": {
    "todoId": "uuid",
    "userId": "uuid",
    "deletedAt": "2025-12-25T13:00:00Z"
  }
}
```

### 5. reminder.triggered
**Published when**: A reminder is due (Phase V feature)
```json
{
  "eventId": "uuid",
  "eventType": "reminder.triggered",
  "timestamp": "2025-12-25T14:00:00Z",
  "version": "1.0",
  "source": "reminder-service",
  "payload": {
    "todoId": "uuid",
    "userId": "uuid",
    "reminderTime": "2025-12-25T14:00:00Z",
    "notificationMethod": "email"
  }
}
```

## Topics Structure

### Topic Naming Convention
```
domain.entity.event-type
```

### Topics
- `todo.todos.created`
- `todo.todos.updated`
- `todo.todos.completed`
- `todo.todos.deleted`
- `todo.reminders.triggered`

### Topic Configuration
```yaml
topics:
  - name: todo.todos.created
    partitions: 3
    replication-factor: 2
    retention-ms: 604800000  # 7 days

  - name: todo.todos.updated
    partitions: 3
    replication-factor: 2
    retention-ms: 604800000

  - name: todo.todos.completed
    partitions: 3
    replication-factor: 2
    retention-ms: 604800000

  - name: todo.todos.deleted
    partitions: 3
    replication-factor: 2
    retention-ms: 2592000000  # 30 days (for audit)
```

## Producer Implementation

### Python Producer
```python
from confluent_kafka import Producer
import json
import uuid
from datetime import datetime

class TodoEventProducer:
    def __init__(self, bootstrap_servers: str):
        self.producer = Producer({
            'bootstrap.servers': bootstrap_servers,
            'client.id': 'todo-service'
        })

    def publish_todo_created(self, todo_data: dict):
        event = {
            "eventId": str(uuid.uuid4()),
            "eventType": "todo.created",
            "timestamp": datetime.utcnow().isoformat(),
            "version": "1.0",
            "source": "todo-service",
            "payload": todo_data
        }

        self.producer.produce(
            topic='todo.todos.created',
            key=str(todo_data['todoId']),
            value=json.dumps(event),
            callback=self._delivery_callback
        )
        self.producer.flush()

    def _delivery_callback(self, err, msg):
        if err:
            print(f'Message delivery failed: {err}')
        else:
            print(f'Message delivered to {msg.topic()} [{msg.partition()}]')
```

## Consumer Implementation

### Python Consumer
```python
from confluent_kafka import Consumer
import json

class TodoEventConsumer:
    def __init__(self, bootstrap_servers: str, group_id: str):
        self.consumer = Consumer({
            'bootstrap.servers': bootstrap_servers,
            'group.id': group_id,
            'auto.offset.reset': 'earliest'
        })

    def subscribe_to_todo_events(self):
        self.consumer.subscribe([
            'todo.todos.created',
            'todo.todos.updated',
            'todo.todos.completed',
            'todo.todos.deleted'
        ])

    def consume_events(self):
        try:
            while True:
                msg = self.consumer.poll(1.0)

                if msg is None:
                    continue
                if msg.error():
                    print(f"Consumer error: {msg.error()}")
                    continue

                event = json.loads(msg.value().decode('utf-8'))
                self.handle_event(event)

        except KeyboardInterrupt:
            pass
        finally:
            self.consumer.close()

    def handle_event(self, event: dict):
        event_type = event['eventType']

        if event_type == 'todo.created':
            self.handle_todo_created(event)
        elif event_type == 'todo.updated':
            self.handle_todo_updated(event)
        # ... handle other events
```

## Dapr Integration

### Pub/Sub Component
```yaml
apiVersion: dapr.io/v1alpha1
kind: Component
metadata:
  name: kafka-pubsub
spec:
  type: pubsub.kafka
  version: v1
  metadata:
    - name: brokers
      value: "kafka:9092"
    - name: consumerGroup
      value: "todo-service-group"
    - name: authType
      value: "none"
```

### Publish via Dapr
```python
import requests

def publish_event_via_dapr(event_type: str, data: dict):
    dapr_url = "http://localhost:3500/v1.0/publish/kafka-pubsub/todo.todos.created"

    event = {
        "eventId": str(uuid.uuid4()),
        "eventType": event_type,
        "timestamp": datetime.utcnow().isoformat(),
        "payload": data
    }

    response = requests.post(dapr_url, json=event)
    return response.status_code == 204
```

## Event Schema Validation

### JSON Schema
```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": ["eventId", "eventType", "timestamp", "version", "source", "payload"],
  "properties": {
    "eventId": {
      "type": "string",
      "format": "uuid"
    },
    "eventType": {
      "type": "string",
      "enum": ["todo.created", "todo.updated", "todo.completed", "todo.deleted"]
    },
    "timestamp": {
      "type": "string",
      "format": "date-time"
    },
    "version": {
      "type": "string"
    },
    "source": {
      "type": "string"
    },
    "payload": {
      "type": "object"
    }
  }
}
```

## Dead Letter Queue
- Failed events moved to `todo.dlq` topic
- Retention: 30 days
- Monitor for processing failures

## Monitoring
- Track publish/consume rates
- Monitor lag per consumer group
- Alert on processing failures
- Track event processing latency

## Success Criteria
- All event types defined
- Producers publishing events
- Consumers processing events
- Dapr integration working
- Schema validation in place
- DLQ configured
- Monitoring active
