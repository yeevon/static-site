import re
from collections import deque
from functools import partial

from nodes.textnode import TextNode, TextType


def extract_markdown_images(text):
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


def extract_markdown_links(text):
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    node_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            node_list.append(node)
            continue
        if node.text.count(delimiter) % 2 != 0:
            raise ValueError("Delimiter not closed properly")

        parts = node.text.split(delimiter)
        for i in range(len(parts)):
            if i % 2 != 0:
                node_list.append(TextNode(str(parts[i]), text_type))
            elif parts[i] != "":
                node_list.append(TextNode(str(parts[i]), TextType.TEXT))
    return node_list


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    node_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            node_list.append(node)
            continue
        text_before_images = deque(re.split(r"!\[[^\]]*\]\([^\)]*\)", node.text))
        for text, src in extract_markdown_images(node.text):
            if text_before_images:
                if text_before_images[0] != "":
                    node_list.append(TextNode(text_before_images[0], TextType.TEXT))
                text_before_images.popleft()
            node_list.append(TextNode(text, TextType.IMAGE, src))
        if text_before_images and text_before_images[0] != "":
            node_list.append(TextNode(text_before_images[0], TextType.TEXT))
    return node_list


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    node_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            node_list.append(node)
            continue
        text_before_links = deque(re.split(r"(?<!!)\[[^\]]*\]\([^\)]*\)", node.text))
        for text, src in extract_markdown_links(node.text):
            if text_before_links:
                if text_before_links[0] != "":
                    node_list.append(TextNode(text_before_links[0], TextType.TEXT))
                text_before_links.popleft()
            node_list.append(TextNode(text, TextType.LINK, src))
        if text_before_links and text_before_links[0] != "":
            node_list.append(TextNode(text_before_links[0], TextType.TEXT))
    return node_list


def text_to_textnodes(text: str) -> list[TextNode]:
    splitters = [
        split_nodes_image,
        split_nodes_link,
        partial(split_nodes_delimiter, delimiter = '```', text_type = TextType.CODE),
        partial(split_nodes_delimiter, delimiter = '`', text_type = TextType.CODE),
        partial(split_nodes_delimiter, delimiter = '**', text_type = TextType.BOLD),
        partial(split_nodes_delimiter, delimiter = '_', text_type = TextType.ITALIC),
    ]
    node_list = [TextNode(text, TextType.TEXT)]
    for split in splitters:
        node_list = split(node_list)
    return node_list
