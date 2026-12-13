import re
import string

from markdown_parser.blocks import Block_Types, block_to_block_type, markdown_to_blocks
from markdown_parser.inline import text_to_textnodes
from nodes.leafnode import LeafNode
from nodes.parentnode import ParentNode
from nodes.textnode import TextNode, TextType


TEXT_TYPE_TAGS = {
    TextType.TEXT: None,
    TextType.ITALIC: "i",
    TextType.BOLD: "b",
    TextType.CODE: "code",
    TextType.LINK: "a",
    TextType.IMAGE: "img",
}


BLOCK_TYPE_TAGS = {
    Block_Types.PARAGRAPH: 'p',
    Block_Types.CODE: "code",
    Block_Types.ORDERED_LIST: "ol",
    Block_Types.UNORDERED_LIST: "ul",
    Block_Types.QUOTE: "blockquote",
    Block_Types.HEADING: "h",
}


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    props = {}
    if text_node.text_type == TextType.IMAGE:
        props["src"] = text_node.url
        props["alt"] = text_node.text
        text = ""
    else:
        if text_node.text_type == TextType.LINK:
            props["href"] = text_node.url
        text = text_node.text
    tag = TEXT_TYPE_TAGS[text_node.text_type]
    return LeafNode(tag, text, props)


def _generate_html_nodes(block):
    return [text_node_to_html_node(node) for node in text_to_textnodes(block)]


def markdown_to_html_node(markdown) -> ParentNode:
    # convert mark done to blocks
    sibling_nodes = []
    for block in markdown_to_blocks(markdown):
        tag_type = block_to_block_type(block)
        if tag_type == Block_Types.CODE:
            clean_block = block.strip('`').strip()
            code = ParentNode(
                BLOCK_TYPE_TAGS[tag_type], _generate_html_nodes(clean_block)
                )
            sibling_nodes.append(ParentNode('pre', [code]))
        elif tag_type == Block_Types.ORDERED_LIST or tag_type == Block_Types.UNORDERED_LIST:
            node_list = []
            for b in block.split('\n'):
                if tag_type == Block_Types.UNORDERED_LIST:
                    clean_block = b.lstrip('-').strip()
                else:
                    clean_block = b.lstrip(string.digits).lstrip('.').strip()
                node_list.append(
                    ParentNode('li',_generate_html_nodes(clean_block))
                )
            sibling_nodes.append(
                ParentNode(BLOCK_TYPE_TAGS[tag_type], node_list)
            )            
        else:
            tag_count = ""
            if Block_Types.QUOTE == tag_type:
                clean_block_list = []
                for b in block.split('\n'):
                    clean_block_list.append(b.lstrip('>').strip())
                clean_block = '\n'.join(clean_block_list)
            elif Block_Types.HEADING == tag_type:
                match = re.match(r"^#+", block)
                if match:
                    tag_count = len(match.group(0   ))
                clean_block = block.lstrip('#').strip()
            else:
                clean_block = block.replace('\n', ' ')
            sibling_nodes.append(
                ParentNode(
                    f"{BLOCK_TYPE_TAGS[tag_type]}{tag_count}", 
                    _generate_html_nodes(clean_block))
            )
    return ParentNode('div', sibling_nodes)
