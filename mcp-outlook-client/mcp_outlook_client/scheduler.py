# scheduler.py
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
import asyncio
from mcp_outlook_client.main import ScheduleNotifierApp

async def job():
    """Scheduled job to send schedule summary."""
    app = ScheduleNotifierApp()
    await app.run()

async def main():
    scheduler = AsyncIOScheduler()
    
    # Schedule for 8 AM every Monday
    scheduler.add_job(
        job,
        CronTrigger(day_of_week='mon', hour=8, minute=0),
        id='weekly_schedule'
    )
    
    scheduler.start()
    print("Scheduler started. Press Ctrl+C to exit.")
    
    try:
        # Keep the script running
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        scheduler.shutdown()

if __name__ == "__main__":
    asyncio.run(main())