import unittest

from markdown_parser.inline import extract_markdown_images, extract_markdown_links


class TestExtractMarkdownImages(unittest.TestCase):
	# — Happy path ————————————————————————————————————————

	def test_single_image(self):
		text = "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
		self.assertListEqual(
			extract_markdown_images(text),
			[("image", "https://i.imgur.com/zjjcJKZ.png")],
		)

	def test_multiple_images_in_order(self):
		text = (
			"This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif)"
			" and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
		)
		self.assertListEqual(
			extract_markdown_images(text),
			[
				("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
				("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
			],
		)

	# — Images vs links ———————————————————————————————————

	def test_ignores_plain_links(self):
		text = "A link [to boot dev](https://www.boot.dev) and no images"
		self.assertListEqual(extract_markdown_images(text), [])

	def test_mixed_returns_only_images(self):
		text = "![img](a.png) and [link](https://x.com)"
		self.assertListEqual(extract_markdown_images(text), [("img", "a.png")])

	# — Edge cases ————————————————————————————————————————

	def test_empty_string(self):
		self.assertListEqual(extract_markdown_images(""), [])

	def test_plain_text_no_markdown(self):
		self.assertListEqual(extract_markdown_images("just some words"), [])

	def test_empty_alt_text(self):
		self.assertListEqual(extract_markdown_images("![](a.png)"), [("", "a.png")])

	def test_image_at_start_and_end_of_string(self):
		self.assertListEqual(
			extract_markdown_images("![a](1.png)![b](2.png)"),
			[("a", "1.png"), ("b", "2.png")],
		)

	def test_stray_bracket_before_image_not_swallowed(self):
		self.assertListEqual(
			extract_markdown_images("[oops ![cat](cat.png)"),
			[("cat", "cat.png")],
		)

	def test_missing_url_parens_not_matched(self):
		self.assertListEqual(extract_markdown_images("![alt] (a.png)"), [])


class TestExtractMarkdownLinks(unittest.TestCase):
	# — Happy path ————————————————————————————————————————

	def test_single_link(self):
		text = "A link [to boot dev](https://www.boot.dev)"
		self.assertListEqual(
			extract_markdown_links(text),
			[("to boot dev", "https://www.boot.dev")],
		)

	def test_multiple_links_in_order(self):
		text = (
			"This is text with a link [to boot dev](https://www.boot.dev)"
			" and [to youtube](https://www.youtube.com/@bootdotdev)"
		)
		self.assertListEqual(
			extract_markdown_links(text),
			[
				("to boot dev", "https://www.boot.dev"),
				("to youtube", "https://www.youtube.com/@bootdotdev"),
			],
		)

	# — Images vs links ———————————————————————————————————

	def test_ignores_images(self):
		text = (
			"This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif)"
			" and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
		)
		self.assertListEqual(extract_markdown_links(text), [])

	def test_mixed_returns_only_links(self):
		text = "![img](a.png) and [link](https://x.com)"
		self.assertListEqual(extract_markdown_links(text), [("link", "https://x.com")])

	def test_image_immediately_followed_by_link(self):
		self.assertListEqual(
			extract_markdown_links("![img](a.png)[link](b.com)"),
			[("link", "b.com")],
		)

	# — Edge cases ————————————————————————————————————————

	def test_empty_string(self):
		self.assertListEqual(extract_markdown_links(""), [])

	def test_plain_text_no_markdown(self):
		self.assertListEqual(extract_markdown_links("just some words"), [])

	def test_link_at_start_of_string(self):
		self.assertListEqual(extract_markdown_links("[home](/)"), [("home", "/")])

	def test_empty_anchor_text(self):
		self.assertListEqual(extract_markdown_links("[](b.com)"), [("", "b.com")])

	def test_stray_bracket_before_link_not_swallowed(self):
		self.assertListEqual(extract_markdown_links("[a [b](y)"), [("b", "y")])

	def test_missing_url_parens_not_matched(self):
		self.assertListEqual(extract_markdown_links("[text] (b.com)"), [])


if __name__ == "__main__":
	unittest.main()
