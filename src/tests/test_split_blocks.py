import unittest

from markdown_parser.blocks import markdown_to_blocks


class TestMarkdownToBlocks(unittest.TestCase):
	def test_markdown_to_blocks(self):
		md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
		blocks = markdown_to_blocks(md)
		self.assertEqual(
			blocks,
			[
				"This is **bolded** paragraph",
				"This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
				"- This is a list\n- with items",
			],
		)

	def test_single_block(self):
		self.assertEqual(markdown_to_blocks("# Heading"), ["# Heading"])

	def test_empty_string_returns_empty_list(self):
		self.assertEqual(markdown_to_blocks(""), [])

	def test_strips_leading_and_trailing_whitespace(self):
		md = "   first block   \n\n\tsecond block\t"
		self.assertEqual(markdown_to_blocks(md), ["first block", "second block"])

	def test_single_newline_does_not_split(self):
		md = "line one\nline two\nline three"
		self.assertEqual(markdown_to_blocks(md), [md])

	def test_excessive_newlines_between_blocks(self):
		for newlines in range(2, 8):
			with self.subTest(newlines=newlines):
				md = "first" + "\n" * newlines + "second"
				self.assertEqual(markdown_to_blocks(md), ["first", "second"])

	def test_trailing_newlines_produce_no_empty_block(self):
		md = "first\n\nsecond\n\n\n"
		self.assertEqual(markdown_to_blocks(md), ["first", "second"])

	def test_whitespace_only_block_is_removed(self):
		md = "first\n\n   \n\nsecond"
		self.assertEqual(markdown_to_blocks(md), ["first", "second"])

	def test_only_newlines_returns_empty_list(self):
		self.assertEqual(markdown_to_blocks("\n\n\n\n\n"), [])

	def test_preserves_inner_indentation(self):
		md = "- item\n  - nested item\n\nparagraph"
		self.assertEqual(
			markdown_to_blocks(md),
			["- item\n  - nested item", "paragraph"],
		)


if __name__ == "__main__":
	unittest.main()
