def page(name):
    from html import escape

    return f"<h1>{escape(name)}</h1>"
