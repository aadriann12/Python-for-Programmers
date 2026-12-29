def links(html):
    from html.parser import HTMLParser

    result = []

    class Parser(HTMLParser):
        def handle_starttag(self, tag, attrs):
            url = dict(attrs).get("href")
            if tag == "a" and url:
                result.append(url)

    parser = Parser()
    parser.feed(html)
    parser.close()
    return result
