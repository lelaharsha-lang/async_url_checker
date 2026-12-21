import asyncio
import time


async def wait():
    await asyncio.sleep(2)


async def serial():
    start = time.perf_counter()
    await wait()
    await wait()
    await wait()
    end = time.perf_counter()
    print(f"time taken for serial:{round(end - start, 2)}")


async def concurrent():
    start = time.perf_counter()
    await asyncio.gather(wait(), wait(), wait())
    end = time.perf_counter()
    print(f"time taken for concurrent:{round(end - start, 2)}")


async def main():
    await serial()
    await concurrent()


asyncio.run(main())
