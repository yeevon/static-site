import unittest

from tests.nodes.htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
	def test_props_to_html(self):
		node = HTMLNode("a", "link", props={"href": "https://someurl.com", "target": "_blank"})
		self.assertEqual(node.props_to_html(), " href=https://someurl.com target=_blank")

	def test_props_to_html_no_props(self):
		self.assertEqual(HTMLNode("p", "text").props_to_html(), "")
		self.assertEqual(HTMLNode("p", "text", props={}).props_to_html(), "")

	def test_no_value_or_children(self):
		with self.assertRaises(TypeError):
			HTMLNode("p")

	def test_to_html_not_implemented(self):
		with self.assertRaises(NotImplementedError):
			HTMLNode("p", "text").to_html()

if __name__ == "__main__":
	unittest.main()
