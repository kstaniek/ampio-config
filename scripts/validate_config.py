"""Validate the served configuration without connecting to a CAN gateway."""

import asyncio
from pathlib import Path

import yaml
from aioampio import AmpioBridge


async def main() -> None:
    """Run the same offline initialization used by the HACS config flow."""
    path = Path(__file__).resolve().parents[1] / "ampio.yaml"
    config = yaml.safe_load(path.read_text(encoding="utf-8"))
    bridge = AmpioBridge(config, interface="waveshare", channel="can0")
    try:
        await bridge.initialize()
    finally:
        await bridge.stop()
    print(f"Validated {len(config['devices'])} devices through aioampio.")


if __name__ == "__main__":
    asyncio.run(main())
