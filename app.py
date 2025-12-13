import tkinter as tk
import customtkinter
import os
import pandas as pd

FONT_TYPE = "helvetica"

class App(customtkinter.CTk):

    def __init__(self):
        super().__init__()

        
        self.fonts = (FONT_TYPE, 15)
        self.filepath = None

        # Form Grrösse un Titel
        self.title("Test GUI")

        self.setup_form()
    
    def setup_form(self):
        
        customtkinter.set_appearance_mode("dark")  # Modes: system (default), light, dark
        customtkinter.set_default_color_theme("blue")  # Themes: blue (default), dark-blue, green

        self.geometry("1000x300")
        self.title("RVK GUI Tool")

        # Layout configuration
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Set Frame
        self.read_file_frame = ReadFileFrame(master=self, header_name="Read CSV File")
        self.read_file_frame.grid(row=0, column=0, padx=20, pady=20, sticky="ew")
    
class ReadFileFrame(customtkinter.CTkFrame):
    def __init__(self, *args, header_name="ReadFileFrame", **kwargs):
        super().__init__(*args, **kwargs)
        
        self.fonts = (FONT_TYPE, 15)
        self.header_name = header_name

        self.setup_form()

    def setup_form(self):

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Label
        self.label = customtkinter.CTkLabel(self, text=self.header_name, font=(FONT_TYPE, 11))
        self.label.grid(row=0, column=0, padx=20, sticky="w")

        # Textbox
        self.textbox = customtkinter.CTkEntry(master=self, placeholder_text="Load Excel file", width=120, font=self.fonts)
        self.textbox.grid(row=1, column=0, padx=10, pady=(0,10), sticky="ew")

        # Select button
        self.button_select = customtkinter.CTkButton(master=self, 
            fg_color="transparent", border_width=2, text_color=("gray10", "#DCE4EE"),
            command=self.button_select_callback, text="Select a file", font=self.fonts)
        self.button_select.grid(row=1, column=1, padx=10, pady=(0,10))
        
        # Open button
        self.button_open = customtkinter.CTkButton(master=self, command=self.button_open_callback, text="Open", font=self.fonts)
        self.button_open.grid(row=1, column=2, padx=10, pady=(0,10))

    def button_select_callback(self):
        """
        Callback function when the select button is pressed
        """
        
        file_name = ReadFileFrame.file_read()

        if file_name is not None:
            # Update textbox with selected file name
            self.textbox.delete(0, tk.END)
            self.textbox.insert(0, file_name)

    def button_open_callback(self):
        """
        Callback function when the open button is pressed
        """
        file_name = self.textbox.get()
        if file_name is not None or len(file_name) != 0:
            # Read CSV file
            try:
                df = pd.read_csv(file_name, index_col=0)
                print("CSV file read successfully.")
                print(df.head())
            except Exception as e:
                print(f"Error reading Excel file: {e}")
            
    @staticmethod
    def file_read():
        """
        Open a file dialog to select a CSV file and return the file path
        """
        current_dir = os.path.abspath(os.path.dirname(__file__))
        file_path = tk.filedialog.askopenfilename(filetypes=[("CSV file","*.csv")],initialdir=current_dir)

        if len(file_path) != 0:
            return file_path
        else:
            # if no file is selected, return None
            return None

if __name__ == "__main__":
    app = App()
    app.mainloop()

