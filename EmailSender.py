from jinja2 import Environment, FileSystemLoader
from email.message import EmailMessage
from dotenv import load_dotenv
import smtplib
import pandas as pd
import os
import time
import random

load_dotenv()


def EmailSender():
  
# ── Load CSV ───────────────────────────────────────────────────
  df = pd.read_csv("output/test_business.csv")
  
  # ── Jinja2 setup ───────────────────────────────────────────────
  env = Environment(loader=FileSystemLoader("templates"))
  
  # ── SMTP connect ───────────────────────────────────────────────
  server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
  server.login(os.getenv("EMAIL_ADDRESS"), os.getenv("PASSWORD"))
  
  # ── Send loop ──────────────────────────────────────────────────
  for index, row in df.iterrows():
  
      # A/B template selection
      if index % 2 == 0:
          template = env.get_template("template1.html")
      else:
          template = env.get_template("template2.html")
  
      # Render HTML
      html = template.render(
          business_name = row["Business Name"] or row["business name"],
          industry      = row["Industry"] or row["industry"],
          city          = row["City"] or row["city"],
          problem       = row["Problem"] or row['problem']
      )
  
      # Build email
      msg            = EmailMessage()
      msg["Subject"] = f"Quick idea for {row['Business Name']}"
      msg["From"]    = os.getenv("EMAIL")
      msg["To"]      = row["Email"]
      msg.set_content(html, subtype="html")
  
      # Send
      server.send_message(msg)
      print(f"Sent to {row['Email']}")
  
  # ── Done ───────────────────────────────────────────────────────
  server.quit()
  print("Campaign complete")