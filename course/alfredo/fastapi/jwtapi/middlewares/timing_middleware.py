import logging
from fastapi import Request
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def timing_middleware(request: Request, call_next):
    start_time = time.time()
    # print(request.headers.get('Authorization'))
    print(request.headers.get("user-agent"))
    print(f"ip = {request.client.host}")
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers['X-Process-Time'] = f'{process_time:.4f}s'
    print(f'{request.method} {request.url.path} -> {response.status_code}: {process_time:.4f}s')
    logger.info("%s %s -> %s %.4fs",
        request.method,
        request.url.path,
        response.status_code,
        process_time
    )
    return response