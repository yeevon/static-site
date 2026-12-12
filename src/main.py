from markdown_parser.to_html import markdown_to_html_node


def main():
    md = """
    ```
    some code
    ```
    """
    print(markdown_to_html_node(md))

if __name__ == "__main__":
    main()

