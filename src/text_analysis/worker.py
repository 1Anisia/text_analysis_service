import time
import threading
from src.text_analysis.storage import (
    get_pending_tasks,
    update_task_result,
    update_task_status
)
from src.text_analysis.analyzer import analyze_text


POLL_INTERVAL = 2  # проверяем БД каждые 2 секунды


def process_pending_tasks():
    tasks = get_pending_tasks()
    for task in tasks:
        task_id = task["id"]
        try:
            update_task_status(task_id, "processing")
            result = analyze_text(task["text"])
            update_task_result(
                task_id,
                language=result["language"],
                sentiment=result["sentiment"],
                keywords=result["keywords"],
                summary=result["summary"]
            )
        except Exception as e:
            print(f"Ошибка при обработке задачи {task_id}: {e}")
            update_task_status(task_id, "failed")


def run_worker():
    print("Воркер запущен")
    while True:
        process_pending_tasks()
        time.sleep(POLL_INTERVAL)


def start_worker():
    thread = threading.Thread(target=run_worker, daemon=True)
    thread.start()