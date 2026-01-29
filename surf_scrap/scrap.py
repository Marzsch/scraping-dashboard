def scrapping(url, path):
    ### --- INSTALLATION --- ###
    import cloudscraper
    from bs4 import BeautifulSoup
    import pandas as pd

    ### --- EXTRACTION OF THE DATA --- ###
    scraper = cloudscraper.create_scraper()
    page = scraper.get(url)
    soup = BeautifulSoup(page.content, 'html.parser')

    ### --- ARRANGE THE DATA --- ###
    tables = soup.find_all("div", class_="forecast-tab")

    all_headers = []

    for tab in tables:
        lines = tab.find("div", class_="content").find_all("div", class_="line")
        header_cells = lines[0].find_all("div", class_="cell")
        headers = []

        for cell in header_cells:
            text = cell.get_text(strip=True)
            if "Vent" in text:
                headers.append("Vitesse Vent")
                headers.append("Direction Vent")
            else:
                headers.append(text)

        headers.insert(0, "Date")
        all_headers.append(headers)

    all_rows = []

    for tab in tables:
        day = tab.find("div", class_="title").get_text(strip=True)
        lines = tab.find("div", class_="content").find_all("div", class_="line")

        for line in lines[1:]:
            if "tides" in line.get("class", []):
                continue

            row_cells = line.find_all("div", class_="cell")
            row = [day]

            for cell in row_cells:
                wind_speed_div = cell.find("div", class_="wind")
                wind_img = cell.find("img")

                if wind_speed_div and wind_img:
                    wind_speed = wind_speed_div.get_text(strip=True)
                    wind_dir = wind_img.get("alt", "").replace("Orientation vent ", "")
                    row.extend([wind_speed, wind_dir])
                else:
                    row.append(cell.get_text(strip=True))

            all_rows.append(row)

    ### --- CREATION OF THE DATAFRAME --- ###
    df = pd.DataFrame(all_rows, columns=headers)

    df.columns.values[1] = "hour"
    df = df.loc[:, df.columns.str.strip() != '']

    df = df.rename(columns={
        "Vagues": "waves_size",
        "Vitesse Vent": "wind_speed",
        "Direction Vent": "wind_direction"
    })

    df = df.drop(columns=['Houle', 'Temps', 'Autres houles'], errors="ignore")

    ### --- EXPORTATION AS CSV --- ###
    df.to_csv(path, index=False)

    return df
