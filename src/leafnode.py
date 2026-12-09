from htmlnode import HTMLNode

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None) -> None:
        if value is None or value == "":
            raise ValueError("LeafNode value cannot be None.")
        super().__init__(tag, value, None, props)

    def to_html(self):
        tag = self.tag
        if self.tag == "" or self.tag is None:
            return self.value
        build_tag = f"<{self.tag}"
        if self.props_to_html() != "":
            build_tag += f" {self.props_to_html()}"
        build_tag += f">{self.value}</{self.tag}>"

    def __repr__(self):
        return f"HTMLNode(\n\t{self.tag},\n\t{self.value},\n\t{self.props_to_html()}\n)"

        