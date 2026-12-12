import unittest

from markdown_parser.inline import split_nodes_delimiter
from nodes.textnode import TextNode, TextType


class TestSplitNodesDelimiter(unittest.TestCase):
	# — Each inline type ——————————————————————————————————

	def test_code_in_middle(self):
		nodes = [TextNode("This is `code` here", TextType.TEXT)]
		self.assertEqual(
			split_nodes_delimiter(nodes, "`", TextType.CODE),
			[
				TextNode("This is ", TextType.TEXT),
				TextNode("code", TextType.CODE),
				TextNode(" here", TextType.TEXT),
			],
		)

	def test_bold(self):
		nodes = [TextNode("This is **bold** text", TextType.TEXT)]
		self.assertEqual(
			split_nodes_delimiter(nodes, "**", TextType.BOLD),
			[
				TextNode("This is ", TextType.TEXT),
				TextNode("bold", TextType.BOLD),
				TextNode(" text", TextType.TEXT),
			],
		)

	def test_italic(self):
		nodes = [TextNode("This is _italic_ text", TextType.TEXT)]
		self.assertEqual(
			split_nodes_delimiter(nodes, "_", TextType.ITALIC),
			[
				TextNode("This is ", TextType.TEXT),
				TextNode("italic", TextType.ITALIC),
				TextNode(" text", TextType.TEXT),
			],
		)

	# — Position and count of delimited sections ——————————

	def test_whole_text_is_delimited(self):
		nodes = [TextNode("`code`", TextType.TEXT)]
		self.assertEqual(
			split_nodes_delimiter(nodes, "`", TextType.CODE),
			[TextNode("code", TextType.CODE)],
		)

	def test_delimited_at_start_and_end(self):
		nodes = [TextNode("`a` middle `b`", TextType.TEXT)]
		self.assertEqual(
			split_nodes_delimiter(nodes, "`", TextType.CODE),
			[
				TextNode("a", TextType.CODE),
				TextNode(" middle ", TextType.TEXT),
				TextNode("b", TextType.CODE),
			],
		)

	def test_multiple_sections(self):
		nodes = [TextNode("one **two** three **four** five", TextType.TEXT)]
		self.assertEqual(
			split_nodes_delimiter(nodes, "**", TextType.BOLD),
			[
				TextNode("one ", TextType.TEXT),
				TextNode("two", TextType.BOLD),
				TextNode(" three ", TextType.TEXT),
				TextNode("four", TextType.BOLD),
				TextNode(" five", TextType.TEXT),
			],
		)

	def test_no_delimiter_returns_node_unchanged(self):
		nodes = [TextNode("plain text", TextType.TEXT)]
		self.assertEqual(
			split_nodes_delimiter(nodes, "`", TextType.CODE),
			[TextNode("plain text", TextType.TEXT)],
		)

	def test_empty_list_returns_empty_list(self):
		self.assertEqual(split_nodes_delimiter([], "`", TextType.CODE), [])

	# — Several input nodes ———————————————————————————————

	def test_non_text_node_passed_through_unchanged(self):
		nodes = [TextNode("already bold", TextType.BOLD)]
		self.assertEqual(
			split_nodes_delimiter(nodes, "`", TextType.CODE),
			[TextNode("already bold", TextType.BOLD)],
		)

	def test_order_kept_when_mixing_text_and_non_text_nodes(self):
		nodes = [
			TextNode("a `b`", TextType.TEXT),
			TextNode("bold", TextType.BOLD),
			TextNode("`c` d", TextType.TEXT),
		]
		self.assertEqual(
			split_nodes_delimiter(nodes, "`", TextType.CODE),
			[
				TextNode("a ", TextType.TEXT),
				TextNode("b", TextType.CODE),
				TextNode("bold", TextType.BOLD),
				TextNode("c", TextType.CODE),
				TextNode(" d", TextType.TEXT),
			],
		)

	def test_does_not_split_on_other_delimiters(self):
		nodes = [TextNode("**bold** and `code`", TextType.TEXT)]
		self.assertEqual(
			split_nodes_delimiter(nodes, "`", TextType.CODE),
			[
				TextNode("**bold** and ", TextType.TEXT),
				TextNode("code", TextType.CODE),
			],
		)

	# — Error paths ———————————————————————————————————————

	def test_unclosed_delimiter_raises_value_error(self):
		nodes = [TextNode("This is `broken", TextType.TEXT)]
		with self.assertRaisesRegex(ValueError, "not closed"):
			split_nodes_delimiter(nodes, "`", TextType.CODE)

	def test_unclosed_delimiter_in_non_text_node_is_ignored(self):
		nodes = [TextNode("odd ` count", TextType.CODE)]
		self.assertEqual(
			split_nodes_delimiter(nodes, "`", TextType.CODE),
			[TextNode("odd ` count", TextType.CODE)],
		)


if __name__ == "__main__":
	unittest.main()
