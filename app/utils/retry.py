import time
from app.utils.logger import logger

def with_retry(func, retries=3, delay=2):
    for attempt in range(retries):
        try:
            return func()
        except Exception as e:
            logger.warning(f"Attempt {attempt+1} failed: {e}")
            if attempt == retries - 1:
                raise e
            time.sleep(delay)