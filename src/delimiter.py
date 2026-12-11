from tests.nodes.textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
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
            elif parts[i] != '':
                node_list.append(TextNode(str(parts[i]), TextType.TEXT))
    return node_list