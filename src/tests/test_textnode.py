import unittest

from tests.nodes.textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
	def test_eq(self):
		node = TextNode("This is a text node", TextType.BOLD)
		node2 = TextNode("This is a text node", TextType.BOLD)
		self.assertEqual(node, node2)

	def test_text_not_eq(self):
		node = TextNode("This is a text", TextType.BOLD)
		node2 = TextNode("This is a text node", TextType.BOLD)
		self.assertNotEqual(node, node2)

	def test_type_not_eq(self):
		node = TextNode("This is a text node", TextType.BOLD)
		node2 = TextNode("This is a text node", TextType.TEXT)
		self.assertNotEqual(node, node2)

	def test_url_not_eq(self):
		node = TextNode("This is a text node", TextType.BOLD)
		node2 = TextNode("This is a text node", TextType.BOLD, "https://someurl.com")
		self.assertNotEqual(node, node2)

	def test_node_no_url_param(self):
		node = TextNode("Test a node", TextType.TEXT)
		self.assertEqual(node.url, None)

	def test_param_values(self):
		text = "Test a node"
		type = TextType.TEXT
		url = "https://someurl.com"
		node = TextNode(text, type, url)
		self.assertEqual(node.text, text)
		self.assertEqual(node.text_type, type)
		self.assertEqual(node.url, url)

	def test_repr(self):
		text = "Test a node"
		type = TextType.TEXT
		url = "https://someurl.com"
		node = TextNode(text, type, url)
		self.assertEqual(node.__repr__(), f"TextNode({text}, {type}, {url})")

	def test_text(self):
		node = TextNode("This is a text node", TextType.TEXT)
		html_node = text_node_to_html_node(node)
		self.assertEqual(html_node.tag, None)
		self.assertEqual(html_node.value, "This is a text node")

if __name__ == "__main__":
	unittest.main()
