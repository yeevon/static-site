from tests.nodes.htmlnode import HTMLNode


class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: dict | None = None) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.tag == "" or self.tag is None:
            return self.value
        return f"<{self.tag}{self.props_to_html}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode(\n\t{self.tag},\n\t{self.value},\n\t{self.props_to_html()}\n)"
