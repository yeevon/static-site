import unittest

from markdown_parser.to_html import text_node_to_html_node
from nodes.textnode import TextNode, TextType


class TestTextNodeToHTMLNode(unittest.TestCase):
	def test_text(self):
		node = TextNode("This is a text node", TextType.TEXT)
		html_node = text_node_to_html_node(node)
		self.assertEqual(html_node.tag, None)
		self.assertEqual(html_node.value, "This is a text node")


if __name__ == "__main__":
	unittest.main()
