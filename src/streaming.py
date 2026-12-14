import asyncio


async def generate_chunks():
    chunks = ["Hello ", "from ", "AI!"]

    for chunk in chunks:
        await asyncio.sleep(0.5)
        yield chunk


async def collect_stream():
    result = ""

    try:
        async for chunk in generate_chunks():
            result += chunk
    except asyncio.CancelledError:
        return result

    return result


async def interrupted_stream():
    result = ""

    try:
        async for chunk in generate_chunks():
            result += chunk

            if len(result) >= 6:
                raise asyncio.CancelledError

    except asyncio.CancelledError:
        return result

    return result