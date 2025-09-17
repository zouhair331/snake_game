from kivy.app import App
from kivy.uix.widget import Widget
from kivy.properties import ObjectProperty
from kivy.lang import Builder
from kivy.core.window import Window



Window.size = (400, 600)



class Wjiha(Widget):
    #elminar todo
    def msh(self):  
        self.ids.hsab_input.text = "0"
        
        
    # elimnar ultimo indix  
    def backspes(self): 
        pr = self.ids.hsab_input.text
        pr = pr [:-1] 
        self.ids.hsab_input.text = pr
    
    
    
    def dot(self):
        pr = self.ids.hsab_input.text
        num = pr.split("+")
        if "+" in pr and "." not in num[-1]:
            pr = f"{pr}."
            self.ids.hsab_input.text = pr
        elif "." in pr: 
            pass
        else:
            pr = f"{pr}."
            self.ids.hsab_input.text = pr
    
       
    # salb   
    def salb(self):
        pr = self.ids.hsab_input.text
        if "-" in pr:
            self.ids.hsab_input.text = f'{pr.replace("-", "")}'
        else:
            self.ids.hsab_input.text = f"-{pr}"
            
       
    # dalt la3dad
    def btn_prs(self, btn):
        adad = self.ids.hsab_input.text
        if "Error" in adad:
            adad = " "
        if adad == "0":
            self.ids.hsab_input.text=" "
            self.ids.hsab_input.text= f"{btn}"
        else:
            self.ids.hsab_input.text= f"{adad}{btn}"

    
    def zaid(self, alama):
        adad = self.ids.hsab_input.text
        self.ids.hsab_input.text= f'{adad} {alama}'
        
        
    def yswi(self):
        adad = self.ids.hsab_input.text
        try:
            natj = eval(adad)
            self.ids.hsab_input.text = str(natj)
        except:
            self.ids.hsab_input.text = "Error"
    
    
    def filmya(self):
        pr = self.ids.hsab_input.text
        natj = float(pr)/100
        self.ids.hsab_input.text = str(natj)        
    
class Myapp(App):
    def build(self):
        return Wjiha()

if __name__ == "__main__":
    Myapp().run()

  