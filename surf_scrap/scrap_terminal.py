from scrap import scrapping

if __name__ == "__main__":

    url ="https://www.surf-report.com/meteo-surf/carcans-plage-s1013.html"
    export_path = "Output/Carcans.csv"

    df = scrapping(url,export_path)

    print("Done")
    print(df.head())