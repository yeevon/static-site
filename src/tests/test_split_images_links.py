import unittest

from markdown_parser.inline import split_nodes_image, split_nodes_link
from nodes.textnode import TextNode, TextType


class TestSplitNodesImage(unittest.TestCase):
	# — Happy path ————————————————————————————————————————

	def test_single_image_in_middle(self):
		node = TextNode("a ![x](y.png) end", TextType.TEXT)
		self.assertListEqual(
			split_nodes_image([node]),
			[
				TextNode("a ", TextType.TEXT),
				TextNode("x", TextType.IMAGE, "y.png"),
				TextNode(" end", TextType.TEXT),
			],
		)

	def test_multiple_images_keep_text_between(self):
		node = TextNode(
			"This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
			" and another ![second image](https://i.imgur.com/3elNhQu.png)",
			TextType.TEXT,
		)
		self.assertListEqual(
			split_nodes_image([node]),
			[
				TextNode("This is text with an ", TextType.TEXT),
				TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
				TextNode(" and another ", TextType.TEXT),
				TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
			],
		)

	def test_three_images_none_skipped(self):
		node = TextNode("x ![i](1) y ![j](2) z ![k](3) w", TextType.TEXT)
		self.assertListEqual(
			split_nodes_image([node]),
			[
				TextNode("x ", TextType.TEXT),
				TextNode("i", TextType.IMAGE, "1"),
				TextNode(" y ", TextType.TEXT),
				TextNode("j", TextType.IMAGE, "2"),
				TextNode(" z ", TextType.TEXT),
				TextNode("k", TextType.IMAGE, "3"),
				TextNode(" w", TextType.TEXT),
			],
		)

	# — No empty text nodes ———————————————————————————————

	def test_image_at_start(self):
		node = TextNode("![cat](cat.png) is cute", TextType.TEXT)
		self.assertListEqual(
			split_nodes_image([node]),
			[
				TextNode("cat", TextType.IMAGE, "cat.png"),
				TextNode(" is cute", TextType.TEXT),
			],
		)

	def test_image_at_end(self):
		node = TextNode("look ![cat](cat.png)", TextType.TEXT)
		self.assertListEqual(
			split_nodes_image([node]),
			[
				TextNode("look ", TextType.TEXT),
				TextNode("cat", TextType.IMAGE, "cat.png"),
			],
		)

	def test_back_to_back_images(self):
		node = TextNode("![a](1.png)![b](2.png)", TextType.TEXT)
		self.assertListEqual(
			split_nodes_image([node]),
			[
				TextNode("a", TextType.IMAGE, "1.png"),
				TextNode("b", TextType.IMAGE, "2.png"),
			],
		)

	def test_only_an_image(self):
		node = TextNode("![a](1.png)", TextType.TEXT)
		self.assertListEqual(
			split_nodes_image([node]),
			[TextNode("a", TextType.IMAGE, "1.png")],
		)

	# — Nodes left alone ——————————————————————————————————

	def test_text_without_images_unchanged(self):
		node = TextNode("hello world!", TextType.TEXT)
		self.assertListEqual(split_nodes_image([node]), [node])

	def test_links_are_left_as_text(self):
		node = TextNode("see [link](b.com) here", TextType.TEXT)
		self.assertListEqual(split_nodes_image([node]), [node])

	def test_non_text_node_passes_through(self):
		node = TextNode("bold ![x](y.png)", TextType.BOLD)
		self.assertListEqual(split_nodes_image([node]), [node])

	def test_multiple_input_nodes_keep_order(self):
		nodes = [
			TextNode("bold", TextType.BOLD),
			TextNode("a ![x](y.png)", TextType.TEXT),
			TextNode("plain", TextType.TEXT),
		]
		self.assertListEqual(
			split_nodes_image(nodes),
			[
				TextNode("bold", TextType.BOLD),
				TextNode("a ", TextType.TEXT),
				TextNode("x", TextType.IMAGE, "y.png"),
				TextNode("plain", TextType.TEXT),
			],
		)

	def test_empty_list(self):
		self.assertListEqual(split_nodes_image([]), [])


class TestSplitNodesLink(unittest.TestCase):
	# — Happy path ————————————————————————————————————————

	def test_multiple_links_keep_text_between(self):
		node = TextNode(
			"This is text with a link [to boot dev](https://www.boot.dev)"
			" and [to youtube](https://www.youtube.com/@bootdotdev)",
			TextType.TEXT,
		)
		self.assertListEqual(
			split_nodes_link([node]),
			[
				TextNode("This is text with a link ", TextType.TEXT),
				TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
				TextNode(" and ", TextType.TEXT),
				TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
			],
		)

	def test_three_links_with_tail(self):
		node = TextNode("see [a](b) and [c](d) and [e](f) end", TextType.TEXT)
		self.assertListEqual(
			split_nodes_link([node]),
			[
				TextNode("see ", TextType.TEXT),
				TextNode("a", TextType.LINK, "b"),
				TextNode(" and ", TextType.TEXT),
				TextNode("c", TextType.LINK, "d"),
				TextNode(" and ", TextType.TEXT),
				TextNode("e", TextType.LINK, "f"),
				TextNode(" end", TextType.TEXT),
			],
		)

	# — No empty text nodes ———————————————————————————————

	def test_link_at_start(self):
		node = TextNode("[home](/) is here", TextType.TEXT)
		self.assertListEqual(
			split_nodes_link([node]),
			[
				TextNode("home", TextType.LINK, "/"),
				TextNode(" is here", TextType.TEXT),
			],
		)

	def test_back_to_back_links(self):
		node = TextNode("[a](b)[c](d)", TextType.TEXT)
		self.assertListEqual(
			split_nodes_link([node]),
			[
				TextNode("a", TextType.LINK, "b"),
				TextNode("c", TextType.LINK, "d"),
			],
		)

	# — Images vs links ———————————————————————————————————

	def test_images_are_left_as_text(self):
		node = TextNode("look ![cat](cat.png) here", TextType.TEXT)
		self.assertListEqual(split_nodes_link([node]), [node])

	def test_mixed_only_splits_links(self):
		node = TextNode("![img](a.png) and [link](b.com) tail", TextType.TEXT)
		self.assertListEqual(
			split_nodes_link([node]),
			[
				TextNode("![img](a.png) and ", TextType.TEXT),
				TextNode("link", TextType.LINK, "b.com"),
				TextNode(" tail", TextType.TEXT),
			],
		)

	def test_image_then_link_chain(self):
		node = TextNode("![img](a.png) and [link](b.com)", TextType.TEXT)
		self.assertListEqual(
			split_nodes_link(split_nodes_image([node])),
			[
				TextNode("img", TextType.IMAGE, "a.png"),
				TextNode(" and ", TextType.TEXT),
				TextNode("link", TextType.LINK, "b.com"),
			],
		)

	# — Nodes left alone ——————————————————————————————————

	def test_text_without_links_unchanged(self):
		node = TextNode("hello (world) [brackets]", TextType.TEXT)
		self.assertListEqual(split_nodes_link([node]), [node])

	def test_non_text_node_passes_through(self):
		node = TextNode("[a](b)", TextType.CODE)
		self.assertListEqual(split_nodes_link([node]), [node])

	def test_empty_list(self):
		self.assertListEqual(split_nodes_link([]), [])


if __name__ == "__main__":
	unittest.main()
