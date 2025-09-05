from dummy_text import Paragraph
import customtkinter as ctk
from timer import CountUpTimer


class ViewGui(ctk.CTk):
  """App view GUI"""
  def __init__(self):
    super().__init__()
    self.title("Typing Speed Test")
    self.geometry("800x600")
    self.configure(fg_color="#1e1e1e")  # Dark background
    self.paragragh = Paragraph()
    self.new_paragraph = self.paragragh.new_paragraph()
    self.keep_checking = True

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    # Main centered frame
    self.center_frame = ctk.CTkFrame(self, fg_color="transparent")
    self.center_frame.pack(expand=True, pady=20)  # expand keeps it centered
    self.center_frame.columnconfigure((0, 1), weight=1)

       # stop button
    self.stop_button = ctk.CTkButton(
       self.center_frame,
       text="Stop",
       text_color="white",
       fg_color="#830606",
       state="disabled"
    )
    self.stop_button.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

    # Time label
    self.time_label = ctk.CTkLabel(
        self.center_frame, 
        text="00:00", 
        font=("Arial", 30)
    )
    self.time_label.grid(row=1, column=0, padx=0, pady=10, sticky="e")

    # Word count label
    self.word_count_label = ctk.CTkLabel(
        self.center_frame, 
        text=f"0/{self.paragragh.count_words()} Words", 
        font=("Arial", 30)
    )
    self.word_count_label.grid(row=1, column=1, padx=20, pady=10, sticky="w")

    # sample_text input
    self.sample_textbox = ctk.CTkTextbox(
      self.center_frame,
      width=500,
      height=160,
      border_width=3,
      corner_radius=5,
      border_color="white",
      fg_color="#DFDFDF",
      font=("Arial", 16),
      text_color="#252525",
      wrap="word"
    )
    self.sample_textbox.grid(row=2, column=0, columnspan=2, pady=10)
    self.sample_textbox.insert("1.0", self.paragragh.paragraph)  # Insert the dummy text

    # Message label
    self.message_label = ctk.CTkLabel(
        self.center_frame, 
        text="Type the above text in this below box", 
        font=("Arial", 14),
        text_color="gray"
    )
    self.message_label.grid(row=3, column=0, columnspan=2, padx=10, pady=15)

    # typing text_box
    self.typing_textbox = ctk.CTkTextbox(
      self.center_frame,
      width=500,
      height=180,
      border_width=3,
      corner_radius=5,
      border_color="grey",
      fg_color="#474747",
      text_color="white",
      font=("Arial", 16),
      wrap="word"
    )
    self.typing_textbox.grid(row=4, column=0, columnspan=2, pady=0)
    self.typing_textbox.focus_set()

    # copyright label
    self.copyright_label = ctk.CTkLabel(
        self.center_frame, 
        text="Built by ThePythoner", 
        font=("Arial", 12),
        text_color="gray"
    )
    self.copyright_label.grid(row=5, column=0, columnspan=2, padx=10, pady=10)

    # Timer instance
    self.timer = CountUpTimer()

    # Start checking typing text box every second
    self.check_typing_textbox()

  def check_typing_textbox(self):
        """Check typing textbox content every second."""
        content = self.typing_textbox.get("1.0", "end-1c")  # get all text without trailing newline
        
        if content != "" and self.keep_checking:
          self.start_timer()  # start timer
          number_of_words = len(content.split())  # number of words in live
          self.word_count_label.configure(text=f"{number_of_words}/{self.paragragh.count_words()} Words")  # display number of words in live
          self.stop_button.configure(
             text="Stop", 
             state="normal",
             fg_color="#830606",
             command=self.stop_timer
          )
        
        self.after(1000, self.check_typing_textbox)  # call again after 1000 ms
  
  def start_timer(self):
      # Start timer and update label automatically
      self.timer.start(callback=lambda t: self.time_label.configure(text=t))

  def stop_timer(self):
     # Stop timer
     self.keep_checking = False  # empty typing textbox
     self.timer.stop()
     self.stop_button.configure(
        text="Reset",
        fg_color="green",
        command=self.reset_timer
     )  # change stop button to reset
  
  def reset_timer(self):
      self.timer.reset()
      self.typing_textbox.delete("0.0", "end")  # empty typing box
      self.time_label.configure(text="00:00")  # change label to 00:00
      self.keep_checking = True

      # generate a new paragraph into sample_text box
      self.paragragh.new_paragraph()
      new_paragraph = self.paragragh.paragraph
      self.sample_textbox.delete("0.0", "end")
      self.sample_textbox.insert("1.0", new_paragraph)