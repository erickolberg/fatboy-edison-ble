# Fatboy Edison the Medium — BLE Controller

Unofficial Python library and CLI tool to control the **Fatboy Edison the Medium** lamp over Bluetooth.

## Installation

```bash
git clone https://github.com/erickolberg/fatboy-edison-ble.git
cd fatboy-edison-ble
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
# Set brightness to 80% and warmth to 50%
python cli.py -b 80 -w 50

# Turn the lamp off
python cli.py --off

# Show all options
python cli.py --help
```

## Protocol

Commands are sent via **Write Without Response** to characteristic `0000ffb1-0000-1000-8000-00805f9b34fb`.

Each command is an 11-byte packet:

| Bytes | Field | Value |
| :--- | :--- | :--- |
| `0–5` | Header | `0B F3 12 CD 07 79` |
| `6` | Brightness | `0x00`–`0x64` (`0`–`100`) |
| `7` | Warmth | `0x00`–`0x64` (`0`–`100`) |
| `8` | Cold | `100 - warmth` |
| `9–10` | Checksum | `CRC16-XMODEM` over bytes `0–8` (little-endian) |

**Off command:** `0B F3 12 CD 07 79 00 00 00 7E F0`

Commands were reverse-engineered by sending controls from the official **Fatboy Light Control** app and capturing traffic using Apple's PacketLogger (Additional Tools for Xcode). The checksum algorithm was identified using https://crccalc.com. 

See an example of three captured commands below:
![PacketLogger capture](assets/edison_ble.png)

## License

MIT License. Not affiliated with Fatboy.