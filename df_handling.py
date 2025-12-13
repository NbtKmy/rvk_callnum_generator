import pandas as pd
from csan.cutter import cutter_call_number, cutter_number
import re
import ast


class DataframeHandling:
    """
    Handle DataFrame operations
    """
    def __init__(self):
        
        self.filepath = None
        self.df = None
        self.titles = None
        self.rvk_list = None
        self.rvk_callnumber = None
        self.signatures_list = None
    
    def load_csv(self, filepath):
        """
        Load CSV file into DataFrame
        """
        self.filepath = filepath
        try:
            self.df = pd.read_csv(self.filepath, index_col=0)
        except Exception as e:
            print(f"Error loading CSV file: {e}")
        
        self.titles = self.df["consolidated_title"].tolist()
        self.rvk_list = self.df["unique_rvk_notations"].tolist()
        return self.titles, self.rvk_list
    
    def create_rvk_callnumber(self, rvk_notation, title):
        """
        Create RVK call numbers using csan library
        For now, the title is used to create the cutter number
        (Normally the last name of the author is used)
        """
        title = re.sub(r'<<.*?>>', "", title)
        title = re.sub(r'&', "", title)
        title = re.sub(r'  ', " ", title)
        title = title.strip()
        title_list = title.split(" ")
        #print(f"DEBUG: first_name is '{title_list[1]}', last_name is '{title_list[0]}'")

        cutter_num = cutter_number(title_list[1], title_list[1])
        cutter_call_num = cutter_call_number(title_list[0], cutter_num)
        
        self.rvk_callnumber = rvk_notation + " " + cutter_call_num
        return self.rvk_callnumber
            

if __name__ == "__main__":
    df_handler = DataframeHandling()
    titles, rvk_notations = df_handler.load_csv("./data/result.csv")

    for title, rvk in zip(titles, rvk_notations):
        notation_list = ast.literal_eval(rvk)
        one_choice = notation_list[0] if len(notation_list) > 0 else "N/A"
        sig = df_handler.create_rvk_callnumber(one_choice[0], title)
        print(f"Title: {title}, RVK Notation: {sig}")

    
