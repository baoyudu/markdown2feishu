# src/markdown2feishu/blocks.py
"""Feishu document block types and factory functions."""

from enum import IntEnum
from typing import Any, Dict, List, Optional


class BlockType(IntEnum):
    """Feishu block type constants."""

    TEXT = 2
    HEADING1 = 3
    HEADING2 = 4
    HEADING3 = 5
    HEADING4 = 6
    HEADING5 = 7
    HEADING6 = 8
    HEADING7 = 9
    HEADING8 = 10
    HEADING9 = 11
    BULLET = 12
    ORDERED = 13
    CODE = 14
    QUOTE = 14
    DIVIDER = 22
    TABLE = 31


def create_text_run(
    content: str,
    bold: bool = False,
    italic: bool = False,
    strikethrough: bool = False,
    underline: bool = False,
    inline_code: bool = False,
    link: Optional[str] = None,
) -> Dict[str, Any]:
    """Create a text run element."""
    style: Dict[str, Any] = {
        "bold": bold,
        "italic": italic,
        "strikethrough": strikethrough,
        "underline": underline,
        "inline_code": inline_code,
    }

    if link:
        style["link"] = {"url": link}

    return {
        "text_run": {
            "content": content,
            "text_element_style": style,
        }
    }


def create_equation(content: str) -> Dict[str, Any]:
    """Create an equation (math formula) element."""
    return {
        "equation": {
            "content": content + "\n",
            "text_element_style": {
                "bold": False,
                "italic": False,
                "strikethrough": False,
                "underline": False,
                "inline_code": False,
            }
        }
    }


def create_text(elements: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Create a text block."""
    return {
        "block_type": BlockType.TEXT,
        "text": {
            "elements": elements,
            "style": {},
        }
    }


def create_heading1(content: str) -> Dict[str, Any]:
    """Create a heading1 block."""
    return {
        "block_type": BlockType.HEADING1,
        "heading1": {
            "elements": [create_text_run(content)],
            "style": {},
        }
    }


def create_heading2(content: str) -> Dict[str, Any]:
    """Create a heading2 block."""
    return {
        "block_type": BlockType.HEADING2,
        "heading2": {
            "elements": [create_text_run(content)],
            "style": {},
        }
    }


def create_heading(level: int, elements: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Create a heading block of specified level."""
    level = max(1, min(9, level))
    block_type = BlockType.HEADING1 + level - 1
    key = f"heading{level}"

    return {
        "block_type": block_type,
        key: {
            "elements": elements,
            "style": {},
        }
    }


def create_bullet(elements: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Create a bullet list item block."""
    return {
        "block_type": BlockType.BULLET,
        "bullet": {
            "elements": elements,
            "style": {},
        }
    }


def create_ordered(elements: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Create an ordered list item block."""
    return {
        "block_type": BlockType.ORDERED,
        "ordered": {
            "elements": elements,
            "style": {},
        }
    }


def create_quote(elements: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Create a quote block."""
    return {
        "block_type": BlockType.QUOTE,
        "quote": {
            "elements": elements,
            "style": {},
        }
    }


def create_code(content: str, language: str = "") -> Dict[str, Any]:
    """Create a code block."""
    return {
        "block_type": BlockType.CODE,
        "code": {
            "elements": [create_text_run(content)],
            "style": {
                "language": language,
            }
        }
    }


def create_divider() -> Dict[str, Any]:
    """Create a divider (horizontal rule) block."""
    return {
        "block_type": BlockType.DIVIDER,
        "divider": {},
    }


def create_table(row_size: int, column_size: int, cells: List[List[str]]) -> Dict[str, Any]:
    """Create a table block structure."""
    return {
        "block_type": BlockType.TABLE,
        "table": {
            "property": {
                "row_size": row_size,
                "column_size": column_size,
            },
            "cells": cells,
        }
    }
