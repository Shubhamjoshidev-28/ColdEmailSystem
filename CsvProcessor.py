import pandas as pd

class CsvProcessor:
    @staticmethod
    def upload(file_path):

        df = pd.read_csv(file_path)

        df.dropna()

        industry_messages = {

           "Restaurant":
           "handling online orders, customer reviews, and table reservations ",
       
           "School":
           "managing admissions, fee reminders, and parent communication.",
       
           "Salon":
           "appointment scheduling and customer follow-ups.",
       
           "Gym":
           "member renewals and attendance tracking.",
       
           "Dental Clinic":
           "appointment reminders and patient record management.",
       
           "Retail Store":
           "inventory updates and customer follow-ups.",
       
           "Marketing Agency":
           "client reporting and repetitive marketing workflows.",
       
           "Hotel":
           "booking management and guest communication."
        }     

        df["Problem"] = (df["Industry"].map(industry_messages).fillna("manual repetetive business operations"))
        df.to_csv('output/test_business.csv',index=False)


       
       
       





        
