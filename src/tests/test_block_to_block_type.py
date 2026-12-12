import unittest

from markdown_parser.blocks import Block_Types, block_to_block_type


class TestBlockToBlockType(unittest.TestCase):
	def assertBlockType(self, cases, expected):
		for block in cases:
			with self.subTest(block=block):
				self.assertEqual(block_to_block_type(block), expected)

	# Headings
	def test_heading_levels_one_to_six(self):
		self.assertBlockType(
			["#" * level + " Heading" for level in range(1, 7)],
			Block_Types.HEADING,
		)

	def test_heading_invalid_forms_are_paragraphs(self):
		self.assertBlockType(
			["####### Too many", "#No space", " # Leading space", "#"],
			Block_Types.PARAGRAPH,
		)

	# Code
	def test_code_block(self):
		self.assertBlockType(
			[
				"```\ncode here\n```",
				"```\nline one\nline two\n```",
				"```python\nprint('hi')\n```",
			],
			Block_Types.CODE,
		)

	def test_code_invalid_forms_are_paragraphs(self):
		self.assertBlockType(
			["```", "```code```", "```\nno closing fence", "no opening fence\n```"],
			Block_Types.PARAGRAPH,
		)

	# Quotes
	def test_quote_block(self):
		self.assertBlockType(
			["> single", "> line one\n> line two", ">no space"],
			Block_Types.QUOTE,
		)

	def test_quote_with_unprefixed_line_is_paragraph(self):
		self.assertBlockType(
			["> line one\nline two", "line one\n> line two"],
			Block_Types.PARAGRAPH,
		)

	# Unordered lists
	def test_unordered_list(self):
		self.assertBlockType(
			["- one", "- one\n- two\n- three"],
			Block_Types.UNORDERED_LIST,
		)

	def test_unordered_list_invalid_forms_are_paragraphs(self):
		self.assertBlockType(
			["-no space", "- one\ntwo", "- one\n-two", "* star item"],
			Block_Types.PARAGRAPH,
		)

	# Ordered lists
	def test_ordered_list(self):
		self.assertBlockType(
			["1. one", "1. one\n2. two\n3. three"],
			Block_Types.ORDERED_LIST,
		)

	def test_ordered_list_double_digit_numbers(self):
		block = "\n".join(f"{i}. item" for i in range(1, 12))
		self.assertEqual(block_to_block_type(block), Block_Types.ORDERED_LIST)

	def test_ordered_list_invalid_forms_are_paragraphs(self):
		self.assertBlockType(
			[
				"2. starts at two",
				"0. starts at zero",
				"1. one\n3. skips",
				"1. one\n1. repeats",
				"1.no space",
				"1) paren",
				"1. one\ntwo",
			],
			Block_Types.PARAGRAPH,
		)

	# Mixed and paragraphs
	def test_mixed_list_types_are_paragraphs(self):
		self.assertBlockType(
			["- one\n1. two", "1. one\n- two", "> quote\n- item"],
			Block_Types.PARAGRAPH,
		)

	def test_plain_paragraph(self):
		self.assertBlockType(
			["just text", "line one\nline two", ""],
			Block_Types.PARAGRAPH,
		)


if __name__ == "__main__":
	unittest.main()
