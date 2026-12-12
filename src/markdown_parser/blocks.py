import re
from enum import Enum


class Block_Types(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(block: str) -> Block_Types:
    lines = block.split("\n")

    if re.match(r"^#{1,6} ", block):
        return Block_Types.HEADING
    if len(lines) > 1 and lines[0].startswith("```") and lines[-1].endswith("```"):
        return Block_Types.CODE
    if all(line.startswith(">") for line in lines):
        return Block_Types.QUOTE
    if all(line.startswith("- ") for line in lines):
        return Block_Types.UNORDERED_LIST
    if all(line.startswith(f"{i}. ") for i, line in enumerate(lines, start=1)):
        return Block_Types.ORDERED_LIST
    return Block_Types.PARAGRAPH


def markdown_to_blocks(markdown: str) -> list:
    blocks = []
    for line in markdown.split("\n\n"):
        line = line.strip()
        if line != "":
            blocks.append(line)
    return blocks
