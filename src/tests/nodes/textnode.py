from enum import Enum

from tests.nodes.leafnode import LeafNode


class TextType(Enum):
    """The kinds of inline text a TextNode can hold."""

    TEXT = None
    ITALIC = "i"
    BOLD = "b"
    CODE = "code"
    LINK = "a"
    IMAGE = "img"

class TextNode:
    """A piece of inline text together with its type and an optional URL.

    Attributes:
        text: The text content of the node.
        text_type: The TextType of the text, such as bold or link.
        url: The target URL for links and images, or None.
    """

    def __init__(self, text, text_type, url = None):
        """Create a node from its text, its TextType and an optional URL."""
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: object) -> bool:
        """Return True if other is a TextNode with the same text, type and URL.

        If other is not a TextNode, return NotImplemented so Python falls
        back to its default comparison.
        """
        if not isinstance(other, TextNode):
            return NotImplemented
        return (
                self.text == other.text and
                self.text_type == other.text_type and
                self.url == other.url
        )

    def __repr__(self):
        """Return a string that shows the node's text, type and URL."""
        return f"TextNode({self.text}, {self.text_type}, {self.url})"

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
    tag = text_node.text_type.value

    return LeafNode(tag, text, props)