"""Mermaid graph drawing utilities."""

from __future__ import annotations

import re
import urllib.parse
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

    # Check if the background color is a hexadecimal color code using regex
    if background_color is not None:
        hex_color_pattern = re.compile(r"^#(?:[0-9a-fA-F]{3}){1,2}$")
        if not hex_color_pattern.match(background_color):
            background_color = f"!{background_color}"

    # URL-encode the background_color to handle special characters like '!'
    encoded_bg_color = urllib.parse.quote(str(background_color), safe="")

    image_url = (
        f"{base_url}/img/{mermaid_syntax_encoded}"
        f"?type={file_type}&bgColor={encoded_bg_color}"
    )

    import urllib.request
    with urllib.request.urlopen(image_url) as response:  # noqa: S310
        image_data = response.read()

    with open(output_file_path, "wb") as f:
        f.write(image_data)
