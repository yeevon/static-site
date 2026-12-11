import unittest
from unittest.mock import MagicMock

from tests.nodes.parentnode import ParentNode


def stub(html):
	"""A fake child node whose to_html() returns a fixed string.

	Keeps these tests about ParentNode only, independent of LeafNode.
	"""
	child = MagicMock()
	child.to_html.return_value = html
	return child


class TestParentNodeToHtml(unittest.TestCase):
	# — Happy paths ———————————————————————————————————————

	def test_single_child_wrapped_in_tag(self):
		node = ParentNode("div", [stub("<span>child</span>")])
		self.assertEqual(node.to_html(), "<div><span>child</span></div>")

	def test_multiple_children_joined_in_order(self):
		node = ParentNode("p", [stub("<b>Bold</b>"), stub("text"), stub("<i>italic</i>")])
		self.assertEqual(node.to_html(), "<p><b>Bold</b>text<i>italic</i></p>")

	def test_nested_parent_renders_grandchild(self):
		inner = ParentNode("span", [stub("<b>grandchild</b>")])
		outer = ParentNode("div", [inner])
		self.assertEqual(outer.to_html(), "<div><span><b>grandchild</b></span></div>")

	def test_nested_parents_with_siblings_at_each_level(self):
		tree = ParentNode("div", [
			ParentNode("p", [stub("a"), stub("b")]),
			stub("c"),
			ParentNode("ul", [ParentNode("li", [stub("d")]), ParentNode("li", [stub("e")])]),
		])
		self.assertEqual(tree.to_html(), "<div><p>ab</p>c<ul><li>d</li><li>e</li></ul></div>")

	def test_calls_each_child_to_html_once(self):
		children = [stub("x"), stub("y"), stub("z")]
		ParentNode("div", children).to_html()
		for child in children:
			child.to_html.assert_called_once_with()

	# — Props —————————————————————————————————————————————

	def test_props_added_to_start_tag_only(self):
		node = ParentNode("div", [stub("hi")], props={"class": "box"})
		self.assertEqual(node.to_html(), "<div class=box>hi</div>")

	def test_empty_props_gives_plain_start_tag(self):
		node = ParentNode("div", [stub("hi")], props={})
		self.assertEqual(node.to_html(), "<div>hi</div>")

	# — Does not change the node ——————————————————————————

	def test_to_html_twice_gives_same_result(self):
		node = ParentNode("div", [stub("a"), stub("b")])
		self.assertEqual(node.to_html(), node.to_html())

	def test_to_html_does_not_mutate_tag_or_children(self):
		children = [stub("a"), stub("b")]
		node = ParentNode("div", children)
		node.to_html()
		self.assertEqual(node.tag, "div")
		self.assertEqual(node.children, children)

	# — Error paths ———————————————————————————————————————

	def test_none_tag_raises_value_error(self):
		with self.assertRaisesRegex(ValueError, "tag is required"):
			ParentNode(None, [stub("a")]).to_html()

	def test_empty_tag_raises_value_error(self):
		with self.assertRaisesRegex(ValueError, "tag is required"):
			ParentNode("", [stub("a")]).to_html()

	def test_empty_children_raises_value_error(self):
		with self.assertRaisesRegex(ValueError, "Children is required"):
			ParentNode("div", []).to_html()

	def test_none_children_rejected_at_construction(self):
		# HTMLNode.__init__ raises before to_html() is ever reached
		with self.assertRaises(TypeError):
			ParentNode("div", None)


if __name__ == "__main__":
	unittest.main()
