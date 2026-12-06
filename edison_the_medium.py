import asyncio
import bleak as bl
from crccheck.crc import Crc16Xmodem

CHAR_UUID = "0000ffb1-0000-1000-8000-00805f9b34fb"
HEADER = "0BF3 12CD 0779"
OFF_COMMAND = bytes.fromhex(f"{HEADER} 0000 007E F0")


def make_command(brightness: int, warmth: int) -> bytes:
    brightness = max(0, min(100, brightness))
    warmth = max(0, min(100, warmth))
    cool = 100 - warmth
    
    payload = bytes.fromhex(HEADER) + bytes([brightness, warmth, cool])
    checksum = Crc16Xmodem.calcbytes(payload, byteorder="little")
    return payload + checksum


async def set_light(client, brightness: int, warmth: int):
    cmd = make_command(brightness, warmth)
    await client.write_gatt_char(CHAR_UUID, cmd, response=False)


async def turn_off(client):
    await client.write_gatt_char(CHAR_UUID, OFF_COMMAND, response=False)


async def main():
    print("Scanning for Edison the Medium...")
    
    lamp = await bl.BleakScanner.find_device_by_name("Edison the Medium")
    if lamp is None:
        print("Lamp not found!")
        return
    
    print(f"Found {lamp.name} at {lamp.address}.")
    print(f"Connecting to {lamp.name}...")
    
    async with bl.BleakClient(lamp) as client:
        if client.is_connected:
            print(f"Successfully connected to {lamp.name}!")

        await set_light(client, 100, 0)
        await asyncio.sleep(0.2)
        await turn_off(client)
        await asyncio.sleep(0.2)


if __name__ == "__main__":
    asyncio.run(main())