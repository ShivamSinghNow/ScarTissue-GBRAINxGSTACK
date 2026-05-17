"""Mermaid graph drawing utilities."""

from __future__ import annotations

import re
from typing import Any


def _render_mermaid_image(
    mermaid_syntax: str,
    output_file_path: str,
    background_color: str | None = "white",
    base_url: str = "https://mermaid.ink",
    file_type: str = "png",
) -> None:
    """Render a Mermaid diagram to an image file via the mermaid.ink API."""
    import base64

    mermaid_syntax_encoded = base64.urlsafe_b64encode(mermaid_syntax.encode()).decode()

    # Inline the hex check — no need for a separate urllib import
    _HEX_COLOR_PATTERN = re.compile(r"^#(?:[0-9a-fA-F]{3}){1,2}$")
    if background_color is not None and not _HEX_COLOR_PATTERN.match(background_color):
        background_color = f"!{background_color}"

    image_url = (
        f"{base_url}/img/{mermaid_syntax_encoded}"
        f"?type={file_type}&bgColor={background_color}"
    )

    import urllib.request
    with urllib.request.urlopen(image_url) as response:  # noqa: S310
        image_data = response.read()

    with open(output_file_path, "wb") as f:
        f.write(image_data)
