from tests.nodes.htmlnode import HTMLNode


class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self):
        if self.tag is None or self.tag == "":
            raise ValueError("A tag is required.")
        if self.children is None or len(self.children) == 0:
            raise ValueError("Children is required.")

        if self.props is None:
            start_tag = f"<{self.tag}>"
        else:
            start_tag = f"<{self.tag}{self.props_to_html()}>"
        end_tag = f"</{self.tag}>"

        html = ""
        for child in self.children:
            html += child.to_html()
        return start_tag + html + end_tag