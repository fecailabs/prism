import argparse
import os
import sys
from pathlib import Path

from rich.console import Console
from rich.panel import Panel

from prism import pipeline
from prism.errors import PrismError
from prism.store import StoreCredentials


BANNER = r"""[bold cyan]
 ____  ____  ___ ____  __  __
|  _ \|  _ \|_ _/ ___||  \/  |
| |_) | |_) || |\___ \| |\/| |
|  __/|  _ < | | ___) | |  | |
|_|   |_| \_\___|____/|_|  |_|
[/bold cyan]
[dim]iOS static analysis workbench[/dim]
"""


def _run_headless(target: str, output_dir: Path, credentials: StoreCredentials | None) -> int:
    console = Console()
    console.print(BANNER)

    def on_progress(update: pipeline.StepUpdate) -> None:
        console.print(f"[cyan]•[/] {update.message}")

    try:
        md_path, json_path = pipeline.run(target, output_dir, credentials, on_progress=on_progress)
    except PrismError as exc:
        console.print(Panel(f"[bold red]Error:[/] {exc}", title="prism", border_style="red"))
        return 1

    console.print(Panel(
        f"[bold green]Analysis complete.[/]\n[white]{md_path}\n{json_path}[/white]",
        title="Reports",
        border_style="green",
    ))
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="prism",
        description="iOS application acquisition and static analysis workbench",
    )
    parser.add_argument(
        "target",
        nargs="?",
        help="Path to an .ipa file, or an App Store bundle id. Omit to launch the TUI.",
    )
    parser.add_argument(
        "-o", "--output-dir",
        default=str(pipeline.DEFAULT_OUTPUT_DIR),
        help=f"Directory for analysis reports (default: {pipeline.DEFAULT_OUTPUT_DIR})",
    )
    parser.add_argument(
        "--apple-id",
        default=os.getenv("PRISM_APPLE_ID"),
        help="Apple ID for App Store downloads (or set PRISM_APPLE_ID)",
    )
    parser.add_argument(
        "--apple-password",
        default=os.getenv("PRISM_APPLE_PASSWORD"),
        help="Apple ID password for App Store downloads (or set PRISM_APPLE_PASSWORD)",
    )
    args = parser.parse_args()

    credentials = None
    if args.apple_id and args.apple_password:
        credentials = StoreCredentials(args.apple_id, args.apple_password)

    if args.target is None:
        from prism.tui import run as run_tui
        run_tui()
        return

    sys.exit(_run_headless(args.target, Path(args.output_dir).expanduser(), credentials))


if __name__ == "__main__":
    main()
