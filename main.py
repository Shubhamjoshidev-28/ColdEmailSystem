from CsvProcessor import CsvProcessor
from EmailSender import EmailSender

processor = CsvProcessor()

processor.upload(r"E:\cold email\data\test.csv")

EmailSender()