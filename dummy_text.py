from dummy_text_generator import generate_paragraph
import random


class Paragraph:
  """New paragraph"""
  def __init__(self):
    self.paragraph = None

  def new_paragraph(self):
    """
    Generates a new paragraph of random X sentences
    """
    number_of_sentences = random.randint(3, 5)  # random X sentences
    paragraph = generate_paragraph(lang='en', sentences=number_of_sentences)
    self.paragraph = paragraph
    
    return paragraph
  
  def count_words(self):
    """
    Returns the number of words in paragraph
    """
    number_of_words = len(self.paragraph.split())
    return number_of_words