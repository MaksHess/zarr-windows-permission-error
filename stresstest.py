import asyncio
import shutil
from pathlib import Path
import numpy as np
import zarr
from zarr.storage import LocalStore

NETWORK_PATH = Path(r"N:\Users\hessmax\temp")
N_RUNS = 100  # number of OME-Zarr containers to create
N_PYRAMID_LEVELS = 10  # arrays per container (mimics pyramid)
SHAPE = (1, 1, 64, 64, 64)
CHUNKS = (1, 1, 64, 64, 64)


async def create_one(run_id: int) -> None:
    zarr_path = NETWORK_PATH / f"stress_test_{run_id}.ome.zarr"
    store = LocalStore(zarr_path)
    group = zarr.open_group(store=store, mode="w")

    # Simulate pyramid: multiple create_array calls in parallel (like ngio does)
    awaitables = [
        group._async_group.create_array(
            name=str(level),
            shape=SHAPE,
            chunks=CHUNKS,
            dtype=np.uint16,
            overwrite=True,
        )
        for level in range(N_PYRAMID_LEVELS)
    ]
    await asyncio.gather(*awaitables)
    print(f"[run {run_id:03d}] OK")


async def main() -> None:
    print(f"Writing to: {NETWORK_PATH}")
    NETWORK_PATH.mkdir(parents=True, exist_ok=True)
    try:
        for i in range(N_RUNS):
            await create_one(i)
            # Clean up as we go to avoid filling the share
            for p in NETWORK_PATH.glob("stress_test_*.ome.zarr"):
                shutil.rmtree(p, ignore_errors=True)
    finally:
        # Clean up anything remaining
        for p in NETWORK_PATH.glob("stress_test_*.ome.zarr"):
            shutil.rmtree(p, ignore_errors=True)


if __name__ == "__main__":
    asyncio.run(main())
