from enum import Enum

class TextType(Enum):
    """The kinds of inline text a TextNode can hold."""

    TEXT = "text"
    ITALIC_TEXT = "italic"
    BOLD_TEXT = "bold"
    CODE_BLOCK = "code"
    ANCHOR_TEXT = "link"
    EMBEDDED_IMAGE = "image"

class TextNode():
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
