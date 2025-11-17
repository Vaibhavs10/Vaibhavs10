from rich import box
from rich.align import Align
from rich.columns import Columns
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console(record=True, width=96)

bio = Table.grid(padding=(0, 1))
bio.add_row("Role", "Head of Developer Experience & Community @ [link=https://huggingface.co]Hugging Face[/]")
bio.add_row("Focus", "Open source, audio & on-device ML; crisp developer guidance")
bio.add_row("Location", "Paris, by way of Delhi")
bio.add_row(
    "Links",
    "[link=https://vaibhavs10.github.io]Website[/]  ·  [link=https://twitter.com/reach_vb]@reach_vb[/]",
)

highlights = Table.grid(padding=(0, 1))
highlights.add_row("Insanely Fast Whisper", "Streaming ASR optimized for real-time use")
highlights.add_row("How to ASR", "Practical recipes for speech recognition")
highlights.add_row("Performance Prediction", "Benchmarking and eval explorations")

interests = Table.grid(padding=(0, 1))
interests.add_row("On-device & LLM inference")
interests.add_row("Evaluations and product-led growth")
interests.add_row("Community-building for open science")

left_panel = Panel(
    Align.left(bio),
    title="[b]Vaibhav (VB) Srivastav",
    subtitle="Computational Linguist · ML Engineer",
    border_style="cyan",
    box=box.ROUNDED,
    padding=(1, 2),
)

right_panel = Panel(
    Columns(
        [
            Panel(interests, title="Focus Areas", border_style="green", box=box.SQUARE),
            Panel(highlights, title="Projects", border_style="magenta", box=box.SQUARE),
        ]
    ),
    border_style="blue",
    box=box.ROUNDED,
    padding=(1, 2),
)

console.print(Columns([left_panel, right_panel]))

CONSOLE_HTML_FORMAT = """\
<pre style="font-family:Menlo,'DejaVu Sans Mono',consolas,'Courier New',monospace">{code}</pre>
"""

console.save_html("README.md", inline_styles=True, code_format=CONSOLE_HTML_FORMAT)
