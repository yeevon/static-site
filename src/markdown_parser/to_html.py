from markdown_parser.blocks import Block_Types, block_to_block_type, markdown_to_blocks
from markdown_parser.inline import text_to_textnodes
from nodes.htmlnode import HTMLNode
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


def markdown_to_html_node(markdown) -> ParentNode:
    # convert mark done to blocks
    sibling_nodes = []
    for block in markdown_to_blocks(markdown):
        type = block_to_block_type(block)
        if type == Block_Types.CODE:
            pass
        elif type == Block_Types.ORDERED_LIST or type == Block_Types.UNORDERED_LIST:
            pass
        else:
            
            if Block_Types.QUOTE == type:
                for b in block
            elif Block_Types.HEADING == type:
                clean_block = clean_block.lstrip('#').strip()
            else:
                clean_block = block.replace('\n', ' ')
            html_nodes = [text_node_to_html_node(node) for node in text_to_textnodes(clean_block)]
            sibling_nodes.append(ParentNode(BLOCK_TYPE_TAGS[type], html_nodes))
        
    return ParentNode('div', sibling_nodes)



    

        