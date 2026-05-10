import sys

class Scraper:
    def get_input_csv_file(self):
         return sys.argv
         if len(sys.argv)<=1:
              raise Exception('please provide csv file!')
         return sys.argv[1]
