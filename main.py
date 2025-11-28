from fpdf import FPDF
class Bill:
    def __init__(self,amount,period):
        """
        to create a bill amount and period
        :param amount:
        :param period:
        """
        self.amount = amount
        self.period = period
class Flatmates:
    def __init__(self,name,days):
        self.name = name
        self.days = days
    def pays (self,bill,total_flatmates):
        sum1=0
        for j in total_flatmates:
            sum1+=j.days
        #print(sum1)
        x=self.days/sum1
        #print(x)
        r=x*bill.amount
        #print(r)
        return r




class Pdf_generator:
    def __init__(self,filename):
        self.filename = filename

    def generate_pdf(self,bill,total_flatmates):
        pdf = FPDF(orientation='p',unit='pt',format="A4")
        pdf.add_page()
        pdf.set_font("Times",size=28,style='B')
        pdf.cell(w=500,h=100,txt="Bill payment ",ln=1,align="C",border=0)
        pdf.set_font("Times",size=24,style='B')
        pdf.cell(w=200,h=100,txt="Flatmate name ",align="C",border=0)
        pdf.cell(w=200, h=100, txt="Period ",align="C", border=0)
        pdf.cell(w=200, h=100, txt="Pays ", ln=1, align="C", border=0)
        for j in total_flatmates:
            pdf.set_font("Times",size=18,style='B')
            pdf.cell(w=200,h=50,txt=j.name, align="C",border=0)
            pdf.cell(w=200,h=50,txt=str(j.days), align="C",border=0)
            pdf.cell(w=200, h=50, txt=str(round(j.pays(bill,total_flatmates),2)), ln=1, align="C", border=0)
        pdf.set_font("Times", size=28, style='B')
        pdf.cell(w=200,h=70,txt="Total Amount ",align="C",border=0)

        pdf.cell(w=250,h=70,txt=str(bill.amount),align="C",border=0)


        pdf.output('ram.pdf')



if __name__=="__main__":

    bill1 = Bill(100,"nov 2025")
    total_flatmates = [Flatmates("Ramanji", 30), Flatmates("Nitesh", 30), Flatmates("Bullet", 30),
                       Flatmates("puchulu", 30), (Flatmates("Kalyan", 30))]

    gen=Pdf_generator("bill1.pdf")
    gen.generate_pdf(bill1,total_flatmates)
