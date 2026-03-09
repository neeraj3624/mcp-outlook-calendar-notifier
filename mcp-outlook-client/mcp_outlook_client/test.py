# test.py
import asyncio
from mcp_outlook_client.main import ScheduleNotifierApp

async def test():
    app = ScheduleNotifierApp()
    
    # Test email formatting
    sample_events = [
        {
            'subject': 'Team Meeting',
            'start': {'dateTime': '2024-01-15T10:00:00'},
            'end': {'dateTime': '2024-01-15T11:00:00'},
            'location': {'displayName': 'Conference Room A'}
        },
        {
            'subject': 'Client Call',
            'start': {'dateTime': '2024-01-16T14:00:00'},
            'end': {'dateTime': '2024-01-16T15:00:00'},
            'location': {'displayName': 'Virtual'}
        }
    ]
    
    summary = app.notifier.format_schedule_summary(sample_events)
    print(summary)
    
    # Uncomment to run full flow (requires configuration)
    # await app.run()

if __name__ == "__main__":
    asyncio.run(test())