import asyncio

async def brew_chai():
    print("brew chai")
    await asyncio.sleep(2)
    print("started")

asyncio.run(brew_chai())