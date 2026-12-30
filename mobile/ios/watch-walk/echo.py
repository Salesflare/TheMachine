"""The sound test's other side for the simulator: sends each frame back over a WebSocket or over two long requests, cuts
the first connection after CUT seconds (the app has to notice and make a new one), and takes pictures (/shot?n=name)."""
import asyncio
import base64
import hashlib
import os
import sys

FRAME, CUT = 972, float(os.environ.get('CUT', '12'))
downs, seen = {}, {'n': 0}


async def back(read, write, name):
    seen['n'] += 1
    end = asyncio.get_running_loop().time() + (CUT if seen['n'] == 1 else 3600)
    count = 0
    try:
        while (left := end - asyncio.get_running_loop().time()) > 0:
            write(await asyncio.wait_for(read(), left))
            count += 1
    except (EOFError, OSError, TimeoutError) as why:
        print(name, 'ended', type(why).__name__, end=' ')
    print(name, count, 'frames', flush=True)


async def client(reader, writer):
    head = (await reader.readuntil(b'\r\n\r\n')).decode()
    path = head.split()[1]
    if path.startswith('/shot?n='):
        await (await asyncio.create_subprocess_exec('xcrun', 'simctl', 'io', os.environ['WALK_DEVICE'], 'screenshot', f"{os.environ['WALK_OUT']}/{path[8:]}.png")).wait()
        writer.write(b'HTTP/1.1 200 OK\r\nContent-Length: 2\r\nConnection: close\r\n\r\nok')
    elif path.endswith('/ws'):
        key = next(line.split(': ')[1] for line in head.split('\r\n') if line.lower().startswith('sec-websocket-key'))
        accept = base64.b64encode(hashlib.sha1((key + '258EAFA5-E914-47DA-95CA-C5AB0DC85B11').encode()).digest()).decode()
        writer.write(f'HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: {accept}\r\n\r\n'.encode())

        async def read():
            top = await reader.readexactly(8)
            assert top[:4] == b'\x82\xfe' + FRAME.to_bytes(2, 'big'), top
            return bytes(b ^ top[4 + i % 4] for i, b in enumerate(await reader.readexactly(FRAME)))
        await back(read, lambda one: writer.write(b'\x82\x7e' + FRAME.to_bytes(2, 'big') + one), 'socket')
    elif '/down/' in path:
        downs.setdefault(path[-16:], asyncio.get_running_loop().create_future()).set_result(writer)
        return
    elif '/up/' in path:
        down = await asyncio.wait_for(downs.setdefault(path[-16:], asyncio.get_running_loop().create_future()), 10)
        down.write(b'HTTP/1.1 200 OK\r\nContent-Type: application/octet-stream\r\nTransfer-Encoding: chunked\r\n\r\n')
        held = bytearray()

        async def read():
            while len(held) < FRAME:
                size = int(await reader.readuntil(b'\r\n'), 16)
                held.extend((await reader.readexactly(size + 2))[:-2])
            one = bytes(held[:FRAME])
            del held[:FRAME]
            return one
        await back(read, lambda one: down.write(b'%x\r\n' % FRAME + one + b'\r\n'), 'requests')
        down.close()
    writer.close()


async def main():
    async with await asyncio.start_server(client, '127.0.0.1', int(sys.argv[1])) as server:
        await server.serve_forever()

asyncio.run(main())
