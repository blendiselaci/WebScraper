from classes.Scraper import Scraper

s=Scraper()

try:
    print(s.get_input_csv_file())

except Exception as e:
    print(f'{e}')