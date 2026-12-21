import asyncio


async def task1():
    print("task 1 initiated")
    await asyncio.sleep(3)
    print("task 1 completed")


async def task2():
    print("task 2 initiated")
    await asyncio.sleep(2)
    print("task 2 completed")


async def semaPhore():
    semaphore = asyncio.Semaphore(5)
    async with semaphore:
        print("checking websites")
        await asyncio.sleep(2)


async def timeOut():
    try:
        async with asyncio.timeout(5):
            print("timeout not exceed.")
            await asyncio.sleep(4)
            print("exact timeout")
            await asyncio.sleep(7)
            print("timeout exceed")
    except TimeoutError:
        print("timeout Exceed....")


async def cancel():
    try:
        print("download initiated.")
        await asyncio.sleep(5)
        print("download completed.")
    except asyncio.CancelledError:
        print("download cancelled.")
        raise


async def check():
    await asyncio.gather(task1(), task2(), semaPhore(), timeOut())
    task = asyncio.create_task(cancel())
    await asyncio.sleep(2)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("download cancelled.....")


asyncio.run(check())
