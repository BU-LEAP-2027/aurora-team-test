from page import build_page

# What the visitor sent in the address. To try it, write for example {"city": "Tokyo"}
VISITOR = {}

with open("page.html", "w", encoding="utf-8") as file:
    file.write(build_page(VISITOR))

print("Now open page.html in your browser")
