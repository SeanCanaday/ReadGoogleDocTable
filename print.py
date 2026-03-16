import requests
from bs4 import BeautifulSoup

def read_table_rows(doc_url):
    # Fetch the document
    response = requests.get(doc_url)
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    points = []
    max_x = 0
    max_y = 0

    # Find table rows
    rows = soup.find_all("tr")

    for row in rows[1:]:  # skip header row
        cols = row.find_all("td")
        if len(cols) < 3:
            continue

        x = int(cols[0].get_text(strip=True))
        char = cols[1].get_text(strip=True)
        y = int(cols[2].get_text(strip=True))

        points.append((char, x, y))
        max_x = max(max_x, x)
        max_y = max(max_y, y)

    # Create grid filled with spaces
    grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]

    # Place characters
    for char, x, y in points:
        grid[y][x] = char

    # Print message
    grid.reverse()
    for row in grid:
        print("".join(row))

read_table_rows('https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub')
read_table_rows('https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub')