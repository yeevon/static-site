import unittest

from markdown_parser.inline import text_to_textnodes
from nodes.textnode import TextNode, TextType


class TestTextToTextNodes(unittest.TestCase):
	# — Course example: every inline type ————————————————

	def test_all_inline_types(self):
		text = (
			"This is **text** with an _italic_ word and a `code block` and an "
			"![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
		)
		self.assertListEqual(
			text_to_textnodes(text),
			[
				TextNode("This is ", TextType.TEXT),
				TextNode("text", TextType.BOLD),
				TextNode(" with an ", TextType.TEXT),
				TextNode("italic", TextType.ITALIC),
				TextNode(" word and a ", TextType.TEXT),
				TextNode("code block", TextType.CODE),
				TextNode(" and an ", TextType.TEXT),
				TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
				TextNode(" and a ", TextType.TEXT),
				TextNode("link", TextType.LINK, "https://boot.dev"),
			],
		)

	# — One type at a time ————————————————————————————————

	def test_plain_text(self):
		self.assertListEqual(
			text_to_textnodes("just plain text"),
			[TextNode("just plain text", TextType.TEXT)],
		)

	def test_only_bold(self):
		self.assertListEqual(
			text_to_textnodes("**bold**"),
			[TextNode("bold", TextType.BOLD)],
		)

	def test_only_italic(self):
		self.assertListEqual(
			text_to_textnodes("an _italic_ word"),
			[
				TextNode("an ", TextType.TEXT),
				TextNode("italic", TextType.ITALIC),
				TextNode(" word", TextType.TEXT),
			],
		)

	def test_only_code(self):
		self.assertListEqual(
			text_to_textnodes("run `ls -la` now"),
			[
				TextNode("run ", TextType.TEXT),
				TextNode("ls -la", TextType.CODE),
				TextNode(" now", TextType.TEXT),
			],
		)

	def test_only_image(self):
		self.assertListEqual(
			text_to_textnodes("![cat](cat.png)"),
			[TextNode("cat", TextType.IMAGE, "cat.png")],
		)

	def test_only_link(self):
		self.assertListEqual(
			text_to_textnodes("[home](/)"),
			[TextNode("home", TextType.LINK, "/")],
		)

	# — Combinations ——————————————————————————————————————

	def test_bold_and_italic_side_by_side(self):
		self.assertListEqual(
			text_to_textnodes("**bold** and _italic_"),
			[
				TextNode("bold", TextType.BOLD),
				TextNode(" and ", TextType.TEXT),
				TextNode("italic", TextType.ITALIC),
			],
		)

	def test_image_and_link_back_to_back(self):
		self.assertListEqual(
			text_to_textnodes("![img](a.png)[link](b.com)"),
			[
				TextNode("img", TextType.IMAGE, "a.png"),
				TextNode("link", TextType.LINK, "b.com"),
			],
		)

	# — Tricky input ——————————————————————————————————————

	def test_underscore_in_link_url(self):
		self.assertListEqual(
			text_to_textnodes("see [docs](https://x.com/my_page_here)"),
			[
				TextNode("see ", TextType.TEXT),
				TextNode("docs", TextType.LINK, "https://x.com/my_page_here"),
			],
		)

	def test_triple_backtick_code(self):
		self.assertListEqual(
			text_to_textnodes("```code```"),
			[TextNode("code", TextType.CODE)],
		)

	# — Errors ————————————————————————————————————————————

	def test_unclosed_bold_raises(self):
		with self.assertRaisesRegex(ValueError, "Delimiter not closed properly"):
			text_to_textnodes("this is **broken")

	def test_unclosed_code_raises(self):
		with self.assertRaisesRegex(ValueError, "Delimiter not closed properly"):
			text_to_textnodes("this is `broken")


if __name__ == "__main__":
	unittest.main()
