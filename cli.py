import argparse
import asyncio
import bleak as bl
from edison_the_medium import set_light, turn_off


def parse_args():
    parser = argparse.ArgumentParser(description="Control Edison the Medium lamp with the CLI.")
    parser.add_argument("-b", "--brightness", type=int, default=100, help="Brightness (0-100)")
    parser.add_argument("-w", "--warmth", type=int, default=100, help="Warmth (0-100)")
    parser.add_argument("--off", action="store_true", help="Turn the lamp off.")
    return parser.parse_args()


async def main():
    args = parse_args()
    
    print("Scanning for Edison the Medium...")
    lamp = await bl.BleakScanner.find_device_by_name("Edison the Medium")
    if lamp is None:
        print("Lamp not found!")
        return
    
    print(f"Found {lamp.name} at {lamp.address}.")
    print(f"Connecting to {lamp.name}...")
    
    async with bl.BleakClient(lamp) as client:
        if args.off:
            await turn_off(client)
            print("Lamp turned off.")
        else:
            await set_light(client, args.brightness, args.warmth)
            print(f"Set lamp to brightness={args.brightness}, warmth={args.warmth}.")
        
        await asyncio.sleep(0.2)


if __name__ == "__main__":
    asyncio.run(main())