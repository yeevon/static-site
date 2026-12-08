from enum import Enum

class TextType(Enum):
    TEXT = "text"
    ITALIC_TEXT = "italic"
    BOLD_TEXT = "bold"
    CODE_BLOCK = "code"
    ANCHOR_TEXT = "link"
    EMBEDDED_IMAGE = "image"

calss TextNode():
    def __init__(self, text, text_type, url = None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: TextNode):
        return (
                self.text == other.text and
                self.text_type == other.text_type and
                self.url == other.url
        )

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type}, {self.url}"
