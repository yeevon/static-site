class HTMLNode:
    def __init__(
        self,
        tag: str | None = None,
        value: str | None = None,
        children: list | None = None,
        props: dict | None = None,
    ) -> None:
        self.tag: str | None = tag
        self.value: str | None = value
        self.children: list[HTMLNode] | None = children
        self.props: dict | None = props

        if self.value is None and self.children is None:
            raise TypeError("Node must have either a value or children")

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self):
        build_string = ""
        if self.props is None or len(self.props) == 0:
            return ""
        for prop in self.props:
            build_string += " " + (prop + "=" + '\"' + self.props[prop] + '\"')
        return build_string

    def __repr__(self):
        return f"HTMLNode(\n\t{self.tag},\n\t{self.value},\n\t{self.children},\n\t{self.props_to_html()}\n)"
