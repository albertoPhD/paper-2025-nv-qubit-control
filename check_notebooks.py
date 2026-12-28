"""Run each notebook in a fresh kernel and directory. Exit on any failed cell."""
from pathlib import Path
import asyncio
import os
import shutil
import sys
import tempfile

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent
BOOKS = ("drive_ratio", "electric_field", "heatmap", "nv_erc",
         "three_state_dynamics", "conventional", "reference_lines")


async def check(name):
    if name not in BOOKS:
        raise ValueError(f"Unknown notebook {name}")
    path = ROOT / (name + ".ipynb")
    book = nbformat.read(path, as_version=4)
    nbformat.validate(book)
    code = [c for c in book.cells if c.cell_type == "code"]
    with tempfile.TemporaryDirectory(prefix="nv-check-") as tmp:
        shutil.copy2(ROOT / "figure-data.zip", tmp)
        client = NotebookClient(book, kernel_name="python3", timeout=900,
                                allow_errors=False, record_timing=False,
                                resources={"metadata": {"path": tmp}})
        def progress(cell, cell_index, **kwargs):
            print(f"{name}  cell {cell_index}/{len(code)}", flush=True)

        client.on_cell_start = progress
        await client.async_execute()
        if any(c.execution_count is None or any(o.output_type == "error" for o in c.outputs)
               for c in code):
            raise AssertionError(f"{path.name} has incomplete or failed cells")
        artifacts = [p for p in Path(tmp).iterdir() if p.suffix in {".pdf", ".csv", ".png"}]
        if not artifacts or any(p.stat().st_size == 0 for p in artifacts):
            raise AssertionError(f"{path.name} produced missing or empty outputs")
    print(f"PASS {name}  {len(code)} cells  {len(artifacts)} exports", flush=True)
    return len(code)


if __name__ == "__main__":
    os.environ.update(MPLBACKEND="Agg", OPENBLAS_NUM_THREADS="1",
                      OMP_NUM_THREADS="1", TQDM_DISABLE="1", PYTHONUTF8="1")
    selected = sys.argv[1:] or BOOKS
    async def main():
        count = 0
        for name in selected:
            count += await check(name)
        print(f"Completed {len(selected)} notebooks and {count} code cells.")

    # ZeroMQ requires add_reader on Windows. Keep each run on one event loop.
    factory = asyncio.SelectorEventLoop if sys.platform == "win32" else None
    with asyncio.Runner(loop_factory=factory) as runner:
        runner.run(main())

