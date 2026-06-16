# -*- coding: cp1252 -*-
import sqlite3
#import messagebox
from tkinter import messagebox
from tkinter import *
#from Tkinter import *
from datetime import datetime
from tkinter import ttk
#import ttk
#from tkFileDialog   import askopenfilename
from tkinter.filedialog import askopenfilename
from tkinter import messagebox
from datetime import datetime,timedelta
import matplotlib.pyplot as plt
import numpy as np
import time
import csv
import os,reportlab
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

from reportlab.lib.pagesizes import letter,A4,landscape
from reportlab.lib.colors import green,red,black,blue,yellow,orange
from reportlab.lib.utils import ImageReader

# doc.setFillColor(green)
basepro = sqlite3.connect('/listasoksb/DATA/ppmo.db')
costapro = sqlite3.connect('/listasoksb/DATA/costosabc.db')
avancpro = sqlite3.connect('/listasoksb/DATA/avances.db')

def About():
    messagebox.showinfo('actualizacion 2020','SOFTWARE AND PLUS ') 
    niko = costapro.execute("select * from presu ")    

def actuaan():
        if messagebox.askyesno("¿Desea continuar?",'Se inicia Calendario :'+str(carpeta+1)) :
            archivo = askopenfilename(title="COLUMNAS  (A) AAAA nuevo  fecha (B) AAAA  (C) MM   (D)DD ")
            try :
                import csv
                with open('%s' % archivo) as csvfile:
                            spamreader = csv.reader(csvfile, delimiter=',')
                            for row in spamreader:
                                nani=row[0]
                                dia1=row[3]
                                mes1=row[2]
                                ani1=row[1]
                                esta=row[4]
                           
                            basepro = sqlite3.connect('/listasoksb/DATA/ppmo.db')
                            basepro.execute("update cale SET ca_ani = ? , ca_fe1 = ?,ca_fe2 = ?,ca_fe3 = ? where ca_ani = ? ",(nani,ani1,mes1,dia1,carpeta))
                            basepro.commit()
                            salida="/LISTASOKsb/"+str(carpeta+1)+"/clavesok"
                            salifi=open('%s.csv' % salida,'w')
                            regla1=str(carpeta+1)
                            salifi.write(regla1+","+carp2+","+carp3+","+carp4+","+carp5)
                            salifi.write("\n")  
                            salifi.close       
                            basepro.execute("delete from MOVI ")
                            basepro.execute("update SQLITE_SEQUENCE set seq=0 WHERE NAME = 'MOVI' ")
                            basepro.execute("delete from MODE ")
                            basepro.execute("update SQLITE_SEQUENCE set seq=0 WHERE NAME = 'MODE' ")
                            avancpro.execute("delete from CABLES ")
                            avancpro.execute("update SQLITE_SEQUENCE set seq=0 WHERE NAME = 'CABLES' ")
                            avancpro.execute("delete from AVANCES ")
                            avancpro.execute("update SQLITE_SEQUENCE set seq=0 WHERE NAME = 'avances' ")
                            avancpro.commit()

                            messagebox.showinfo('Iniciacion de captura ') 
                            basepro.commit()
                            
            except :
                  messagebox.showinfo('NO SE INICIO  ','SIN CAMBIOS ')
        else :
           print  ('no quiere')

  
    
def histo():
    global carpeta,carp1,carp2,carp3,carp4,carp5,carpar,carpimp
    archivo = askopenfilename(title="Clave y USUARIO ")
    import csv
    with open('%s' % archivo) as csvfile:
                spamreader = csv.reader(csvfile, delimiter=',')
                for row in spamreader:
                    lacla=row[0]
                    lanom=row[1]
                    carp1=row[0]
                    carp2=row[1]
                    carp3=row[2]
                    carp4=row[3]
                    carp5=row[4]
                    carpar=row[5]
                    carpimp=float(row[6])
                basepro = sqlite3.connect('/listasoksb/DATA/ppmo.db')
                
                niko =basepro.execute("select * from CALE where CA_ANI = '%s' " % (lacla))
                try :
                    fechai = niko.fetchone()
                    
                    anio=fechai[1]
                    carpeta=fechai[0]
                    mes =fechai[2]
                    dia =fechai[3]
                    #fecha=datetime(anio,mes,dia)

                    if carp4=="Super Bananas del Sur SPR de RL" :
                        if carp3=="SBS 101117 J28" and carp5=="TUXTLA CHICO CHIAPAS":
                            messagebox.showinfo('ENTRA   ','CLAVE CORRECTA ')
                            root.title(" MANO DE OBRA  V. SQLlite+PY 4.2 "+str(carpeta)+" usuario "+lanom) 
                        else :
                            messagebox.showinfo('LICENCIA CADUCA   ','ERRORES 2 ')
                            basepro=""      
                    else :
                        messagebox.showinfo('LICENCIA CADUCA ','ERRORES 1 ')
                        basepro=""
                            
                except :
                    messagebox.showinfo('inCORRECTA   ','ERRORES  ')
                    basepro=""      
 
def actuaco():
    archivo = askopenfilename(title="Catalogo de cargos a: formato cvs clave/nombre del cargo")
    try :
        basepro.execute("delete from COST ")
        basepro.execute("update SQLITE_SEQUENCE set seq=0 WHERE NAME = 'COST' ")
        import csv
        with open('%s' % archivo) as csvfile:
            spamreader = csv.reader(csvfile, delimiter=',')
            for row in spamreader:
                lacla=row[0]
                lanom=row[1]
                basepro.execute('insert into cost (co_cla,co_nom) values (?,?)',   
                [lacla,lanom])
        basepro.commit()
        messagebox.showinfo('DATOS ACTUALIZADOS','MUY BIEN ') 
    
    except:
       messagebox.showinfo('NO SE CARGO DATOS ','SIN MOVIMIENTOS ')
        
def actuala():
    archivo = askopenfilename(title="Catalogo de labores a cargar formato cvs clave/nombre labor/unidad/precio/contable/bsc(VFA)/")
    try :
        basepro.execute("delete from labo")
        import csv
        with open('%s' % archivo) as csvfile:
            spamreader = csv.reader(csvfile, delimiter=',')
            for row in spamreader:
                lacla=row[0]
                lanom=row[1]
                launi=row[2]
                lapre=row[3]
                lacon=row[4]
                labsc=row[5]
                latip=row[6]
                basepro.execute('insert into labo (la_cla,la_nom,la_uni,la_pre,la_con,la_bsc,la_tip) values (?,?,?,?,?,?,?)',   
                [lacla,lanom,launi,lapre,lacon,labsc,latip])
                
        basepro.commit()
        messagebox.showinfo('DATOS ACTUALIZADOS','MUY BIEN ')
    except :
        messagebox.showinfo('NO SE CARGO labores  ','SIN MOVIMIENTOS ')

        
def actuade():
    archivo = askopenfilename(title="Descuentos a cargar formato cvs trab/labor/impo/cargo/sem/fecha/enca")
    import csv
    with open('%s' % archivo) as csvfile:
        spamreader = csv.reader(csvfile, delimiter=',')
        for row in spamreader:
            trabx=row[0]
            traby=int(trabx)
            labo=row[1]
            cant=row[2]
            perc=cant
            preu=float(perc)/float(cant)
            carg=row[3]
            semx=row[4]
            fech=row[5]
            encar=row[6]
            
            trab = str("%04d" % traby)
            basepro.execute('insert into mode (mo_enc,mo_tra,mo_fec,mo_lab,mo_car,mo_pun,mo_can,mo_gan,mo_sem) values (?,?,?,?,?,?,?,?,?)',   
            [encar,trab,fech,labo,carg,preu,cant,perc,semx])
            
    basepro.commit()
    messagebox.showinfo('DATOS ACTUALIZADOS','MUY BIEN ')
           
def actuaex():
    print ('catalgo')

def actual():
     archivo = askopenfilename(title="catalogo de Empleados a cargar formato cvs pat/mat/nom/cla/fecha/encargado")
     try :
         basepro.execute("delete from empl")
         #basepro.execute("update SQLITE_SEQUENCE set seq=0 WHERE NAME = 'EMPL' ")

         # archivo
         import csv
         with open('%s' % archivo) as csvfile:
            spamreader = csv.reader(csvfile, delimiter=',')
            for row in spamreader:
                paterno=row[0]
                materno=row[1]
                nombre=row[2]
                clave=row[3]
                clav2=str("%04d" % int(clave))
                fecha=row[4]
                encar=row[5]
                num=clave[2:]
                cp=clave[0:1]
                cm=clave[1:2]
                # row
                basepro.execute('insert into empl (em_cla,em_nom,em_pat,em_mat,em_ing,em_rep,em_num,em_le1,em_le2) values (?,?,?,?,?,?,?,?,?)' ,   
                                    [clav2,nombre,paterno,materno,fecha,encar,clave,cp,cm])
       
            messagebox.showinfo('DATOS ACTUALIZADOS','MUY BIEN ')
            basepro.commit()
     except :
          messagebox.showinfo('NO SE CARGO empleados  ','SIN MOVIMIENTOS ')
          
class Application(Frame):

  
    def pago1(self):
        
        pagosm.set(' ')
        pagosx = 0
        self.txten_nom.configure(state='normal')
        if truco=="CABLE" :
            self.txten_has.configure(state='normal')
            self.txtre_pag.configure(state='normal')

        self.txten_nom.focus()

    def pago2(self):
        global pagosx
        tx=1
        pagosx = 1
        
        pacla=StringVar()
        self.txten_cla.configure(state='normal',textvariable=pacla)
        self.txten_cla.focus()        

    def pago3(self):
        global pagosx
        tx=1
        pagosx = 2
        
        pacla=StringVar()
        self.txten_cla.configure(state='normal',textvariable=pacla)
        self.txten_cla.focus()
        
 


    def presu1(self,evt):
        if truco == "INDIABC" :
             pacla =  self.txtin_cla.get()
        else :
             pacla =  self.txten_cla.get()
        pacl2 = int(pacla)
        inpre =  self.txten_pre.get()
        inpr2 = float(inpre)
        spresu = self.txten_sin.get()
        apresu = self.txtca_car.get()
        apres2 = int(apresu)
        inicia = int(spresu)
        while inicia < 54 :
              #niko =basepro.execute("select * from pago where pa_cla = '%s' " % (pacla))
              if truco == "INDIABC" :
                  niko =costapro.execute("select * from indica where in_sem = '%s' and in_are = '%s' and in_tip = '%s' " % (inicia,apresu,pacl2))
              else :    
                  niko =costapro.execute("select * from presu where in_sem = '%s' and in_are = '%s' and in_tip = '%s' " % (inicia,apresu,pacl2))

              lista = 0
              for row  in niko.fetchall():
                  lista = 1

              if lista== 0:
                 if truco == "INDIABC" :
                    costapro.execute('insert into indica (in_tip,in_are,in_pre,in_sem) values (?,?,?,?)',
                                    [pacl2,apres2,inpr2,inicia])
                 else : 
                    costapro.execute('insert into presu (in_tip,in_are,in_pre,in_sem) values (?,?,?,?)',
                                     [pacl2,apres2,inpr2,inicia])

              else :
                 if truco == "INDIABC" :
                    costapro.execute("update indica SET in_pre = ? where in_sem = ? and in_are = ? and in_tip = ?",(inpr2,inicia,apresu,pacl2)) 
                 else :
                    costapro.execute("update presu SET in_pre = ? where in_sem = ? and in_are = ? and in_tip = ?",(inpr2,inicia,apresu,pacl2)) 

  
              inicia = inicia + 1
              #print inicia
       
        costapro.commit()
        self.lista.delete(0,END)
        if truco == "INDIABC" :
            niko =costapro.execute("select * from indica where in_are = '%s' and in_tip = '%s' order by in_sem " % (apresu,pacl2))
            self.lista.insert(END,"Indicador    Area       Cantidad     Semana ")
        else :
            niko =costapro.execute("select * from presu where in_are = '%s' and in_tip = '%s' order by in_sem " % (apresu,pacl2))
            
            self.lista.insert(END,"Tipo Labor    Area       Presupuesto    Semana ")
        for row1 in niko.fetchall() :
                        cambio = str(row1[0]).rjust(20) + str(row1[1]).rjust(15) + " $ :"+str(round(row1[2],2)).rjust(15) + "  " +str(row1[3])
                        
                        #+ " " + str(row1[1].rjust(10)) + " $ " + str(row1[2],rjust(10)) + "   " + str(row1[3])
                        #str(round(paga,2)).rjust(10))
                        self.lista.insert(END,cambio)
   

        messagebox.showinfo('DATOS ACTUALIZADOS')

    def pagog(self,evt):
        if truco=="INDIABC":
                   self.txten_pre.configure(state='normal') 
                   
                   self.txtca_car.configure(state='normal')
                   #self.txtca_car.focus()
                   self.txten_sin.configure(state='normal')
                   #self.txten_sin.focus()
  
        
        else :    
            panom = self.txten_nom.get()
            pacla = self.txten_cla.get()
            # pagosx
            if pagosx == 0 :
                if truco=="REPO":
                   basepro.execute('insert into pago (pa_nom) values (?)',[panom])
                if truco=="ENCA":
                   basepro.execute('insert into repo (re_nom) values (?)',[panom]) 
                if truco=="COST":
                   basepro.execute('insert into cost (co_nom) values (?)',[panom]) 
                   #DELETE FROM sqlite_sequence WHERE name = 'your_table';
                if truco=="TIPO":
                   basepro.execute('insert into tipo (ti_nom) values (?)',[panom]) 
                if truco=="CABLE":
                   avancpro.execute('insert into CABLES (CA_nom) values (?)',[panom]) 
                   self.txtre_pag.configure(state='normal')
                   #abc= avancpro.execute('select last_insert_rowid()')
                   #print int(abc)
                
            else :
                if pagosx == 1 :
                    if truco=="REPO" :
                       basepro.execute("update pago SET PA_NOM = ? where pa_cla = ? ",(panom,pacla))
                    if truco=="COST" :
                       basepro.execute("update COST SET CO_NOM = ? where CO_cla = ? ",(panom,pacla))
                    if truco=="TIPO" :
                       basepro.execute("update TIPO SET TI_NOM = ? where TI_cla = ? ",(panom,pacla))
                    if truco=="TIPOABC" :
                       self.txten_pre.configure(state='normal') 
                       
                       self.txtca_car.configure(state='normal')
                       #self.txtca_car.focus()
                       self.txten_sin.configure(state='normal')
                       #self.txten_sin.focus()
                       self.txten_pre.focus()
                       
                       
                    if truco=="ENCA":
                        basepro.execute("update REPO SET RE_NOM = ? where RE_cla = ? ",(panom,pacla))
                        self.txtre_pag.configure(state='normal')
                        self.txtre_pag.focus()


                    if truco=="CABLE":
                        avancpro.execute("update cables SET ca_NOM = ? where ca_cab = ? ",(panom,pacla))
                        self.txtre_pag.configure(state='normal')
                        self.txten_has.configure(state='normal')
                        self.txten_has.focus()
                        
                        
                        
                    #baseTRES.execute(" UPDATE saldos SET sa_cos = ? where sa_sem = ?  and sa_are = ? ", (ccos,cla,area))
                
                    
                 
            basepro.commit()
            avancpro.commit()
            self.actualiza()
            #messagebox.showinfo('DATOS ACTUALIZADOS','MUY BIEN ')
           
            self.txten_nom.configure(state='disabled')
            self.txten_cla.configure(state='disabled')
      
 
    def repo(self,evt):
        pacla=self.txten_cla.get()
        
        repagx=self.txtre_pag.get()
        repag = int(repagx[0:4])

        if truco=="CABLE" :
           rehas = float(self.txten_has.get())
           panom = self.txten_nom.get()
               
           if pagosx==0 :
               avancpro.execute('insert into CABLES (CA_nom,ca_has,ca_are) values (?,?,?)',[panom,rehas,repag]) 

           else :
                
               avancpro.execute("update CABLES SET ca_are = ? , ca_has = ? , ca_nom = ?  where ca_cab = ? ",(repag,rehas,panom,pacla))
        
        else :
            basepro.execute("update REPO SET RE_pag = ? where RE_cla = ? ",(repag,pacla))
        
        basepro.commit()
        avancpro.commit()
        self.actualiza()
        self.txtre_pag.configure(state="disabled")

        if truco=="CABLE":
            self.txten_nom.configure(state="disabled")
            self.txten_has.configure(state="disabled")
            
                
    def pagogi(self,evt):
         pacla = int(self.txtin_cla.get())
         if pacla == 1 or pacla == 2 :
             respu=[]
             respu.append("inicia")
             respu.append("Hectareas")
             respu.append("Cajas ")
             
             self.txten_nom.configure(state='normal')
             okletra = respu[pacla]
             pagosm.set(okletra)
             self.txten_nom.focus() 
             
          
    def pagogei(self,evt):
        pacla = int(self.txtin_cla.get())
        
    def pagoge(self,evt):
        
        pacla = int(self.txten_cla.get())
        if truco=="REPO" :
           niko =basepro.execute("select * from pago where pa_cla = '%s' " % (pacla))
           
        if truco=="ENCA" :
           niko =basepro.execute("select * from REPO where RE_cla = '%s' " % (pacla))

        if truco == "COST" :
           niko =basepro.execute("select * from cost where co_cla = '%s' " % (pacla))

        if truco == "TIPO" or truco == "TIPOABC":
           niko =basepro.execute("select * from tipo where ti_cla = '%s' " % (pacla))

        if truco == "CABLE":
           niko =avancpro.execute("select * from cables where ca_cab = '%s' " % (pacla))
          
        letra = niko.fetchone()
        okletra = letra[1]
        
        #print okletra
        #self.txten_nom.delete(0 , END)
        #self.txten_nom.insert(0 , okletra)
        
        pagosm.set(okletra)
        if pagosx == 1 :
            
            self.txten_nom.icursor(0)
            self.txten_nom.configure(state='normal') 
            
            if truco == "CABLE" :
                self.txten_has.configure(state='normal')
                self.txtre_pag.configure(state='normal')
                pagosha.set(letra[3])
            self.txten_nom.focus()
        else :
            amio = messagebox.askyesno("¿Desea Eliminar ?", okletra)
            
            if amio :
                if truco == "REPO":
                    
                    basepro.execute("delete from pago where pa_cla = '%s' " % (pacla))
                if truco =="ENCA":
                    basepro.execute("delete from repo where re_cla = '%s' " % (pacla))
                if truco =="COST":
                    basepro.execute("delete from COST where pa_cla = '%s' " % (pacla))
                if truco =="TIPO":
                    basepro.execute("delete from TIPO where ti_cla = '%s' " % (pacla))
                if truco =="CABLE":
                    avancpro.execute("delete from CABLES where ca_cab = '%s' " % (pacla))
                    avancpro.commit()
                    
                basepro.commit()
                self.actualiza()    
                #messagebox.showinfo('DATOS ACTUALIZADOS','MUY BIEN ')
            
    def enca1(event):
        print ("clave del encargado")
             
    def enca(self):
        global truco
        truco = "ENCA"
        
        self.pagoenca()
        
    def pago(self):
        global truco
        truco="REPO"
        self.pagoenca()

    def costo(self):
        global truco
        truco="COST"
        self.pagoenca()
        
    def tipo(self):
        global truco
        
        truco="TIPO"
        self.pagoenca()

    def tipoabc(self):
        global truco
        
        truco="TIPOABC"
        self.presuabc()
 

    def actualentra(self):
        LETRA=self.txtca_sem.get()
        niko =basepro.execute("select * from MOVI where MO_SEM == '%s' order by acceso desc limit 55 " % (LETRA))
        self.lista2.delete(0,END)
        
        for row1 in niko.fetchall() :
               cambio = "sem - : "+str(row1[7])+" Dia "+ row1[2] + "  trab " + row1[1] + "  $ " + str(row1[6])
               self.lista2.insert(END,cambio)
 
        self.txtca_fec.configure(state = 'disabled')
        self.txtca_lab.configure(state = 'disabled')
        self.txtca_car.configure(state = 'disabled')
        self.txtca_uni.configure(state = 'disabled')
         
        
    def actualiza(self):
        global pagosx,doc,y
        pagosx = 0
        if truco=="REPO":
           ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/PAGADOR"+".pdf"
           salida="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/pagad"
           salifi=open('%s.csv' % salida,'w')
           #salifi = csv.writer(fsalifi,delimiter=' ',  quoting=csv.QUOTE_MINIMAL)
           doc = canvas.Canvas(ryas,pagesize=letter)
           #ryas="/LISTASOK/REPORTE/PAGADOR"+".pdf"
           self.lista.delete(0,END)
           self.txten_cla.delete(0,END)
           
           niko =basepro.execute("select * from pago" )
           y = 700
           self.encabeza()
           for row1 in niko.fetchall() :
                    cambio = str(row1[0]) + " " + row1[1]
                    self.lista.insert(END,cambio)
                    doc.drawString( 5, y, cambio)
                    regla1=str(row1[0])
                    regla2=row1[1]
                    salifi.write(regla1+","+regla2)
                    salifi.write("\n")
                   
                    y=y-20
           self.lista.place(x=50, y = 80)    
           salifi.close
           doc.save()  

        if truco=="ENCA":
           ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/ENCARGADO"+".pdf"
           salida="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/encarga"
           #salifi=open('%s.txt' % salida,'w')
           salifi=open('%s.csv' % salida,'w')
           doc = canvas.Canvas(ryas,pagesize=letter)
           self.lista.configure(state="normal")
           gano = 0
           self.lista.delete(0,END)
           niko =basepro.execute("select * from REPO" )
           y  = 700
           self.encabeza()
           for row1 in niko.fetchall() :
                    cambio = str(row1[0]) + " " + row1[1] + " " + str(row1[3])
                    self.lista.insert(END,cambio)
                    doc.drawString( 5, y, cambio)
                    y=y-20
                    regla1=str(row1[0])
                    regla2=row1[1]
                    regla3=str(row1[3])
                    salifi.write(regla1+","+regla2+","+regla3)
                    salifi.write("\n")
 
           salifi.close      
           self.lista.place(x=50, y = 80)
           doc.save()  

        if truco=="CABLE":
           ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/CABLES"+".pdf"
           salida="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/CABLES"
           #salifi=open('%s.txt' % salida,'w')
           salifi=open('%s.csv' % salida,'w')
           doc = canvas.Canvas(ryas,pagesize=letter)
           self.lista.configure(state="normal")
           gano = 0
           self.lista.delete(0,END)
           niko =avancpro.execute("select * from cables order by ca_are,ca_cab " )
           y  = 700
           self.encabeza()
           salifi.write("area "+","+" nombre "+","+"cable"+","+"superficie")
           salifi.write("\n")
           for row1 in niko.fetchall() :
                    cambio = str(row1[0]) + " " + row1[1]+" " + str(row1[2]) + " :" + str(row1[3])
                    self.lista.insert(END,cambio)
                    doc.drawString( 5, y, cambio)
                    y=y-20
                    regla1=str(row1[0])
                    regla2=str(row1[2])
                    regla3=str(row1[3])
                    salifi.write(regla1+","+row1[1]+","+regla2+","+regla3)
                    salifi.write("\n")
 
           salifi.close      
           self.lista.place(x=50, y = 80)
           doc.save()  



        if truco=="COST":
           ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/CENTROC"+".pdf"
           salida="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/centro"
           salifi=open('%s.csv' % salida,'w')

           doc = canvas.Canvas(ryas,pagesize=letter)
           self.lista.configure(state="normal")
           gano = 0
           self.lista.delete(0,END)
           niko =basepro.execute("select * from cost ORDER BY CO_CLA" )
           y = 700
           self.encabeza()
           for row1 in niko.fetchall() :
                    cambio = str(row1[0]) + " " + row1[1]
                    self.lista.insert(END,cambio)
                    doc.drawString( 5, y, cambio)
                    y=y-20
                    regla1=str(row1[0])
                    regla2=row1[1]
                    salifi.write(regla1+","+regla2)
                    salifi.write("\n")
                    
                    if y<20 :
                       doc.showPage()
                       self.encabeza()
                       y=700
           salifi.close
           self.lista.place(x=50, y = 80)    
           doc.save()
           
        if truco=="TIPO" :
           ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/TIPOSL"+".pdf"
           salida="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/tipos"
           salifi=open('%s.csv' % salida,'w')

           doc = canvas.Canvas(ryas,pagesize=letter)
           self.lista.configure(state="normal")
           gano = 0
           self.lista.delete(0,END)
           niko =basepro.execute("select * from tipo ORDER BY TI_CLA" )
           y = 700
           self.encabeza()
           for row1 in niko.fetchall() :
                    cambio = str(row1[0]) + " " + row1[1]
                    self.lista.insert(END,cambio)
                    doc.drawString( 5, y, cambio)
                    y=y-20
                    regla1=str(row1[0])
                    regla2=row1[1]
                    salifi.write(regla1+","+regla2)
                    salifi.write("\n")
           salifi.close         
           self.lista.place(x=50, y = 80)    
           doc.save()  
        if truco=="LABO" :
           ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/LABORES"+".pdf"
           salida="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/labore"
           salifi=open('%s.csv' % salida,'w')

           doc = canvas.Canvas(ryas,pagesize=letter)
           self.lista.configure(state="normal")
           gano = 0
           self.lista.delete(0,END)
           niko =basepro.execute("select * from labo order by la_tip,la_cla" )
           y = 700
           self.encabeza() 
           for row1 in niko.fetchall() :
                cambio = str(row1[0]) + " " + row1[1] + " " + row1[2] + " " + str(row1[3])
                self.lista.insert(END,cambio)
                doc.drawString( 5, y, cambio)
                y=y-20
                if y<20 :
                   doc.showPage()
                   self.encabeza()
                   y=700
                regla1=str(row1[0])
                regla2=row1[1]
                regla3=row1[2]
                regla4=str(row1[3])
                regla5=str(row1[6])
                salifi.write(regla1+","+regla2+","+regla3+","+regla4+","+regla5)
                salifi.write("\n")
                    

           salifi.close     
           self.lista.place(x=50, y = 280)    
           doc.save()
           
        if truco=="TRAB":
            ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/EMPLEA"+".pdf"
            salida="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/emple"
            salifi=open('%s.csv' % salida,'w')

            doc = canvas.Canvas(ryas,pagesize=letter)
            self.lista.configure(state="normal")
            gano = 0
            self.lista.delete(0,END)
            niko =basepro.execute("select * from empl ORDER BY EM_CLA" )
            y = 700
            self.encabeza()
            for row1 in niko.fetchall() :
                cambio = row1[0] + " " + row1[1] + " " + row1[2] + " " + row1[3]
                self.lista.insert(END,cambio)
                doc.drawString( 5, y, cambio+"  "+row1[4]+" "+row1[8])
                y=y-20
                regla1=str(row1[0])
                regla2=row1[1]+" "+row1[2]+" "+row1[3]
                salifi.write(regla1+","+regla2+","+row1[8]+","+row1[7])
                salifi.write("\n")
                    
                if y<20 :
                   doc.showPage()
                   self.encabeza()
            salifi.close   
            doc.save()   
        if truco == "RESERVA":
          self.lista2.delete(0,END)
          
          sembu = self.txtca_sem.get()
          sembux = self.txtca_sem2.get()
          caare = int(self.txtca_lab.get())
          cargo = int(self.txtca_car.get())
          #niko =basepro.execute("select * from movi where mo_tra = '%s'  and mo_car = '%s'") % (labo,cargo)
          niko =basepro.execute("select * from movi where mo_lab = '%s' and mo_car = '%s' and mo_sem >= '%s' and mo_sem<= '%s' " % (caare,cargo,sembu,str(sembux)))
          ggrupal=0
          for row1 in niko.fetchall() :
               #print row1
               ggrupal = ggrupal + row1[6]
               cambio = "sem - : "+str(row1[7])+" Dia "+ row1[2] + "  trab " + row1[1] + "  $ " + str(row1[6])
               self.lista2.insert(END,cambio)
               
          self.lista2.insert(END," GLOBAL :$"+str(ggrupal))     

        if truco == "RESEAVA":
          salida="/LISTASOKsb/"+str(carpeta)+"/REPORTE/exptxt/caan"
          salifi=open('%s.csv' % salida,'w')

          self.lista2.delete(0,END)
          sembu = int(self.txtca_sem.get())
          sembux = (sembu)
          caare = int(self.txtca_lab.get())
          cargo = self.txtca_car.get()

          vaca = "S"
          toro = prd.find(vaca)
          nume = prd[toro+1:toro+2]
          nume2 = prd[toro+2:toro+3]
          if nume2=="P":
              sembux = (sembu)-int(nume)
              niko =avancpro.execute("select * from avances where av_lab = '%s' and av_are = '%s' and av_sem >= '%s' and av_sem<= '%s' order by av_cab asc,av_sem desc" % (caare,cargo,sembux,sembu))
          else :
              #niko =basepro.execute("select * from movi where mo_tra = '%s'  and mo_car = '%s'") % (labo,cargo)
              niko =avancpro.execute("select * from avances where av_lab = '%s' and av_are = '%s' and av_sem >= '%s' and av_sem<= '%s' order by av_cab" % (caare,cargo,sembux,sembu))

          ggrupal=0
          ah=0
          salifi.write("semana"+","+ "fecha" + "," + "trabajador" + "," + "cable "+ "," + "avance")
          salifi.write("\n")
          salifi.write("area"+","+cargo+","+" labor "+","+str(caare))
          salifi.write("\n")
          ai=0
          for row1 in niko.fetchall() :
               #print row1
               if ah==0 :
                  ah=row1[3]
                  ai=0
               if ah == row1[3] :
                   
 #                  ggrupal = ggrupal + row1[4]
                   cambio = "sem - : "+str(row1[0])+" Dia "+ row1[7] + "  trab " + str(row1[8]) + "  cab " + str(row1[3]) + "  has: " + str(row1[4])
                   self.lista2.insert(END,cambio)
                   salifi.write(str(row1[0])+","+ row1[7] + "," + str(row1[8]) + "," + str(row1[3]) + "," + str(row1[4]))
                   salifi.write("\n")

                   ai = ai + row1[4]
                      
               else :
                   self.lista2.insert(END," suma cable :"+str(ai))
                   ai=0
                   ah=0

          if ai!=0:         
                   self.lista2.insert(END," suma cable :"+str(ai))
                   ai=0
                   ah=0

          salifi.close()

    def pagoenca(self):
        global pagosm,pagosx
        
        tx=0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        tx2 = StringVar()
        pagosm = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
        self.txten_cla = Entry(root2,textvariable=tx1,width=10,state='disabled')
        self.txten_cla.bind("<Return>",self.pagoge)
        self.txten_nom = Entry(root2,width=25,textvariable=pagosm,state='disabled')
        self.txten_nom.bind("<Return>",self.pagog)

        
        root2.focus_set()
        root2.grab_set()
        self.txten_cla.delete(0,'end')
        self.txten_nom.delete(0,'end')
        root2.geometry("500x400+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        self.txten_cla.grid(column = 0 , row = 2)
        self.txten_nom.grid(column = 1 , row = 2)
        nbutton = Button(root2,text="Nuevo",fg="blue",command=self.pago1)
        nbutton.grid(column = 0,row = 3 )
        ebutton = Button(root2,text="Editar",fg="green",command=self.pago2)
        ebutton.grid(column = 1,row = 3 )
        self.bbutton = Button(root2,text="Eliminar",fg="red",command=self.pago3)
        self.bbutton.grid(column = 2,row = 3 )
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.grid(column = 3,row = 3 )
        
        lblmy = Label(root2,text=" Clave  ",font=("Arial ",16))
        lblmx = Label(root2,text=" Nombre ",font=("Arial ",16))

        self.lista = Listbox(root2,height=15,width=50)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista.configure(yscrollcommand=self.scrollbar.set,state='disabled')
        


        
        if truco=="REPO"  :
           self.actualiza()
           root2.title("CENTROS DE COBRO ")
           self.lista.configure(state="normal")
           gano = 0
           self.actualiza()

        
        if truco == "ENCA" :
           lblmz = Label(root2,text=" C.pagador ",font=("Arial ",16))
           lblmz.grid(column = 2, row = 1 )
           #self.txtre_pag = Entry(root2,textvariable=tx2,width=10,state='disabled')
           #self.txtre_pag.bind("<Return>",self.repo)
           #self.txtre_pag.grid(column = 2 , row = 2)
           valores = []
           niko =basepro.execute("select * from pago ")
           for correcto in niko.fetchall():
               clmi = correcto[0]
               muy=str("%04d" % clmi) + " " + correcto[1]
               valores.append(muy)
                
           self.txtre_pag = ttk.Combobox(root2,values=valores,state='disabled')
           self.txtre_pag.bind('<<ComboboxSelected>>',self.repo)
           #combobox.bind('<<ComboboxSelected>>', handler)
           self.txtre_pag.grid(column = 2 , row = 2)
 


           root2.title("ENCARGADOS "+carp3)
           self.actualiza()
 



        if truco == "COST" :
           root2.title("CENTRO DE COSTOS "+carp3)
           self.actualiza()


           
        if truco == "TIPO" :
           root2.title("TIPOS DE LABOR (AGRUPAMIENTO)"+carp3)
           self.actualiza()
  

        lblmx.grid(column = 1, row = 1 )
        lblmy.grid(column = 0, row = 1 )
        root2.deiconify()
 
        #txten_cla.configure(state='enabled')
        nbutton.focus()
        root2.wait_window(root2)
        





    def buscae(self,evt):
        global puntos
        if truco=="TRAB"  or truco=="CATAT" :
           caare = int(self.txttr_enc.get())
        else :   
           caare = int(self.txtca_are.get())
        try :
            niko =basepro.execute("select * from repo where re_cla = '%s' " % (caare))
            si =1
            self.lblmxn.place(x=200,y=30)
            for nina in niko.fetchall():
                
                okletra=nina[1]
                si = si + 1
            if si == 1 :
               okletra = ('verifique no existe')
               self.lblmxn.configure(text=okletra,font=("Arial ",12))
               
               puntos[1]=0
            else :
               puntos[1]=1
               #nbutton.focus()
               if truco=="TRAB" or truco=="CATAT":
                   self.txttr_enc.configure(state='normal')
                   self.lblmxn.configure(text=okletra,font=("Arial ",12))
                   if truco=="CATAT":
                       self.txttr_enc.configure(state='disabled')
                       self.txttr_fol.configure(state='disabled')
                       
                       
                   else :    
                       self.trabp()
               else :    
                   self.txtca_are.configure(state="disabled")
                   self.lblmxn.configure(text=okletra,font=("Arial ",12))
                   self.capts()
               
        except ValueError:
               no = 0

    def buscat(self,evt):
        
        global vuelta,saldook,accesos,sembu,sembux
        if truco=="CATAT":
           #truco="CATAT"
           self.gbutton.configure(state="normal")
          
           caare = self.txttr_fol.get()
        else :
           caare = self.txtca_tra.get()
           self.lblmyn.place(x=150,y=100)
        try :
            prospecto=1
            if prospecto == 1 :
               niko =basepro.execute("select * from empl where em_cla = '%s' " % (caare))
            else :
               self.lblmyn.place(x=250,y=90)
               try :
                 ultimo = int(caare)
               except ValueError:
                   ultimo=0

               nuevo = str("%04d" % ultimo)
               niko =basepro.execute("select * from empl where em_cla = '%s' " % (nuevo))
               caare = nuevo
               if truco=="CATAT" :
                  print ('ok')
               else :
                  oklki=0 
                  #self.txtca_tra.delete(0,END)
                  #self.txtca_tra.insert(0,nuevo)
            si =1
            for nina in niko.fetchall():
                emn=nina[1]
                emp=nina[2]
                emm=nina[3]
                emi=nina[4]
                emr=nina[7]
                eme=nina[8]
                okletra=nina[1] + " " + emp + " " + emm
                si = si + 1
            if si == 1 :
               puntos[3]=0
               
               okletra = ('verifique no existe')
               self.lblmyn.configure(text=okletra,font=("Arial ",12))
             
            else :
               if truco=="CATAT" :
                   self.trabe()
                   self.txttr_enc.insert(END,eme)
                   self.txttr_nom.insert(END,emn)
                   self.txttr_pat.insert(END,emp)
                   self.txttr_mat.insert(END,emm)
                   self.txttr_fin.insert(END,emi)
                   self.txttr_rfc.insert(END,emr)
                   self.trabe2()
                   
                   #self.txttr_rfc.configure(state='normal') 
                   
               else :    
                   sembu = self.txtca_sem.get()
                   sembux = int(sembu) + 1
                   if truco == "DESC":
                      sembux = int(sembu) + 1
                      sembu2 = int(sembu)
                      #print type(sembu2),type(sembux),type(caare)
                      nikeo =basepro.execute("select * from movi where mo_tra = '%s' and mo_sem >= '%s' and mo_sem<= '%s' " % (caare,sembu,str(sembux)))
                      
                   else :
                       if carpar == "par":
                          if int(sembu)%2 == 0:
                             sembux = int(sembu) - 1
                          else :
                             sembux = int(sembu) + 1
                       else :
                          if int(sembu)%2 == 0:
                             sembux = int(sembu) + 1
                          else :
                             sembux = int(sembu) - 1
                           
                       nikeol=basepro.execute("select * from movi where mo_tra = '%s' and mo_sem = '%s' " % (caare,sembux))
                       self.listados.configure(state="normal")
                       gano = 0
                       accesos=[]
                       self.listados.delete(0,END)
                       for row1 in nikeol.fetchall() :
                                cambio = "D-" + row1[2] + " $ " + str(row1[6])+ " L-"+str(row1[3])+ " C-"+str(row1[8])
                                recibe = str(row1[9])
                                accesos.append(recibe)
                                self.listados.insert(END,cambio)
                                premio = row1[6]
                                gano = gano + premio
                           
                       self.listados.insert(END,"Semana "+str(sembux)+" $"+str(gano))


                       nikeo =basepro.execute("select * from movi where mo_tra = '%s' and mo_sem = '%s' " % (caare,sembu))


                   
                   self.lista.configure(state="normal")
                   gano = 0
                   accesos=[]
                   self.lista.delete(0,END)
                   for row1 in nikeo.fetchall() :
                        cambio = "D-" + row1[2] + " $ " + str(row1[6])+ " L-"+str(row1[3])+ " C-"+str(row1[8])
                        recibe = str(row1[9])
                        accesos.append(recibe)
                        self.lista.insert(END,cambio)
                        premio = row1[6]
                        gano = gano + premio
                   
                   self.lista.insert(END,"Semana $"+str(gano))
                   if truco=="DESC" :
                       nikde =basepro.execute("select * from mode where mo_tra = '%s' and mo_sem = '%s' or mo_sem = '%s' " % (caare,sembu,str(sembux)))
                       pago = 0
                       agrega = 0
                       for row2 in nikde.fetchall() :
                            
                            cambio = "D- "+row2[2] + "   $" + str(row2[6])+ " L-"+str(row2[3])
                            self.lista.insert(END,cambio)
                            premio = row2[6]

                            if row2[3] > 8000 :
                               pago = pago + premio
                            else :
                               agrega = agrega +premio
                           
                       self.lista.insert(END,"Descuento  $:"+str(pago))
                       self.lista.insert(END,"Saldo A:  $:"+str(gano+agrega-pago))
                       saldook = gano +agrega - pago
                   self.lista.place(x=210, y = 250)
                   puntos[3]=1
                   #nbutton.focus()
                   self.txtca_are.configure(state="disabled")
                   self.lblmyn.configure(text=okletra,font=("Arial ",12))
                   #*self.txtca_tra.configure(state="disabled")
                   self.captc()
                   vuelta = 1
                   
        except sqlite3.OperationalError as error:    
            print ("problemas con la BD")


    def buscaf(self,evt):
        global mespo
        try :
          
          cafec = int(self.txtca_fec.get())
          sema = int(self.txtca_sem.get())
          
          #print sema
          rigor = 2
          if rigor == 1 :
              anio=datetime.now()
              ania=anio.year
              niko =basepro.execute("select * from CALE where CA_ANI = '%s' " % (ania))
              
          else :
              niko =basepro.execute("select * from CALE  ")
              
          fechai = niko.fetchone()    
          anio=fechai[1]
          mes =fechai[2]
          dia =fechai[3]
          fecha=datetime(anio,mes,dia)
          
          fechaf=fecha
          semana = 1
          for busla in range(1,sema+1) :
              fechai = fecha
              fechaf = fechai + timedelta(days=6)
              fecha =  fechaf + timedelta(days=1)
              # fechai,fechaf

          fechaac=fechai
          #self.lblnf.configure(text=fechaf)
          #self.lblnf = Label(root2,text=" Dia ",font=("Arial ",16))
          self.lblnf.place(x=20, y = 120)
          sipasa=0
          #pfechaac=datetime.strptime(fechaac, '%m/%d/%y')
          #self.lblnf.configure(text=pfechaac)
          ar=1
          dale1=""
          while fechaac <= fechaf :
              if ar==1 :
                 dale1=fechaac
                 ar=2
              if int(cafec) == fechaac.day :
                 mespxo = fechaac.month
                 mespo = "/"+str(mespxo)
                 # fechaac.day
                 sipasa=1
              fechaac = fechaac + timedelta(days=1)
              
          if sipasa == 0 :
               puntos[4]=0
               #p*rint ('numero erroneo')
               #self.lblnf = Label(root2,text=" Dia ",font=("Arial ",16))
               self.lblnf.place(x=20, y = 180)
               self.lblnf.configure(text=dale1)
               
       


               
          else :
               puntos[4]=1
               self.lblnf.configure(text=" Dia ")
               self.captd()
               
        except ValueError:
            print ("debe ser numero")

            
    def buscaalgo(self):
         global diasuma,diadest
         trab=self.txtca_tra.get()
         fech=self.txtca_fec.get()
         fech=fech + mespo
         labo=self.txtca_lab.get()
         #nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),EMPL.EM_NOM,empl.em_pat,empl.em_mat,EMPL.em_rep  from movi inner join empl on empl.em_cla = movi.mo_tra where mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_TRA order by mo_tra " % (sembu,sembux))
        
         hastam = basepro.execute ("SELECT  mo_fec, mo_tra, mo_lab, mo_can,labo.la_cla, labo.la_uni FROM movi inner join labo on labo.la_cla = movi.mo_lab where mo_fec =? and mo_tra =? ",(fech,trab)) 
         diasuma=0
         diadest=0
         for algo in hastam.fetchall():
             if algo[5]=="DIA":
                diasuma = diasuma + algo[3]
             else:
                diadest = diadest + algo[3]
             
             
        
    def buscal(self,evt):
        
        global vuelta,puni,prd,prd2,prd3
        calab = self.txtca_lab.get()
        try :
            
            niko =basepro.execute("select * from LABO where la_cla = '%s' " % (calab))
            si =1
            #self.trablimpia()
            for nina in niko.fetchall():
                
                okletra=nina[1]
                vuelta = float(nina[3])
                prd = nina[5]
                prd2 =nina[2]
                
                self.buscaalgo()  
                si = si + 1
            if si == 1 :
               okletra = ('verifique no existe')
               puntos[5]=0
            else :
               
               #nbutton.focus()
               self.lbllab.configure(text=okletra,font=("Arial ",12))
               self.lbluni.configure(text=vuelta,font=("Arial ",12))
               puni = vuelta
               #*self.txtca_tra.configure(state="disabled")
               puntos[5]=1
               if truco=="RESERVA":
                  vuelta = 1
               else :
                   self.captf()
                   vuelta = 1
                   
        except sqlite3.OperationalError as error:    
                    print ("problemas con la BD")





    def buscaa(self,evt):
        global vuelta,puni,puntos
       
        cacar = self.txtca_car.get()
        try :
            niko =basepro.execute("select * from COST where co_cla = '%s' " % (cacar))
            si =1
            for nina in niko.fetchall():
                
                okletra=nina[1]
                si = si + 1
            if si == 1 :
               okletra = ('verifique no existe')
               puntos[6]=0
            else :
               
               #nbutton.focus()
               
               self.lblcar.configure(text=okletra,font=("Arial ",12))
               #*self.txtca_tra.configure(state="disabled")
               puntos[6]=1
               if truco=="RESERVA" or truco=="RESEAVA":
                   vuelta=1
               else :    
                   self.capth()
                   vuelta = 1

               
        except sqlite3.OperationalError as error:    
            print ("problemas con la BD")
            

    def buscau(self,evt):
        global puni
        cauni = float(self.txtca_uni.get())
        
        if diasuma>0 :
           messagebox.showinfo('Verifique  ','Ya esta reportado esta fEcha can:'+str(diasuma))
      
        
        vaca = "?"
        toro = prd.find(vaca)
        algo=0
        if toro>0:
            nume = prd[toro+1:toro+7]
            
            if diadest + cauni > float(nume) :
               messagebox.showinfo('Verifique  ','Su avance del dia es mul alto '+str(diadest+cauni))
            else :
                algo=1
        else :
              algo=1
              
        if algo==1 :
                
                #nume2 = prd[toro+2:toro+3]
                
                try :
                  error1 = 1
                  cauni = float(self.txtca_uni.get())
                  if error1 == 1 :
                     gano = cauni
                     if puni== 0 :
                        puni = gano
                     else :
                        cauni = gano/puni
                  else :
           
                       
                     if prd2=="DIA" :
                        if cauni>1:
                           cauni=1
                        
            
                     if prd2=="Tardeo" :
                        if cauni>1.33:
                           cauni=1.33
                           
                        
                     gano = cauni * puni
                     
                  self.lblgan.configure(text=gano,font=("Arial ",12))
                  #self.lblgan.place(x=495,y=220)
                  puntos[7]=1
                  self.captgraba()
                  vaca = "S"
                  toro = prd.find(vaca)
                  nume = prd[toro+1:toro+2]
                  if int(nume)==0 :
                      sinavance=0
                  else :    
                     self.capti() 

                except ValueError:
                    puntos[7]=0
                    # ("debe ser numero")

    def buscasem(self,evt):
        try :
           cafec = int(self.txtca_sem.get())
           if cafec>=1 and cafec<55:
              puntos[2]=1
              self.captb()     
           else :
              puntos[2]=0 
        except ValueError:
            print ('ok')
       
    

        
    def buscatipo(self,evt):
        pacla = self.txttr_enc.get()
        niko =basepro.execute("select * from tipo where ti_cla = '%s' " % (pacla))
        abc= 0
        for niles in niko.fetchall() :
            letra = niles[1]
            abc = 1
        if abc == 1 :
           self.lblenc.configure(text=letra) 
           self.txtla_cla.configure(state='normal')
           self.txtla_cla.focus()
            
        #print okletra
        #self.txten_nom.delete(0 , END)
        #self.txten_nom.insert(0 , okletra)

    def buscact(self,evt):
        global superficie,hasv,acumula
    
        pacla = self.txtca_cab.get()
        if len(pacla) == 0:
            self.txtca_car.configure(state="disabled")
            self.txtca_cab.configure(state="disabled")
            self.txtca_ava.configure(state="disabled")
            self.txtca_tra.focus()
        else :    
            niko =avancpro.execute("select * from cables where ca_cab = '%s' " % (pacla))
            abc= 0
            superficie = 0
            cacar = self.txtca_car.get()
            for niles in niko.fetchall() :
                letra = niles[1]
                aread = niles[0]
                if aread ==  int(cacar) :
                   abc = 1
                   superficie = niles[3]          
            if abc == 1 :
               self.lblcab.configure(text=letra) 
               self.txtca_ava.configure(state='normal')
               self.listatres.delete(0,END)
               vaca = "S"
               toro = prd.find(vaca)
               nume = prd[toro+1:toro+2]
               #print prd,vaca,toro,nume
               hasv = superficie * int(nume)
               self.listatres.insert(END,"sup: "+str(superficie)+ " X "+(nume)+" ="+str(hasv))                       
               acumula = 0
               semxa = self.txtca_sem.get()
               #cargo = self.txtca_car.get()
               #labor = self.txtca_lab.get()
               cable = self.txtca_cab.get()
               hastam = avancpro.execute ("SELECT  * FROM AVANCES where AV_sem =? and AV_ARE =? and av_lab =? and av_cab = ? order by AV_LAB,av_sem ",(semxa,cargo,labor,cable)) 
               for niko in hastam.fetchall():
                    acumula = acumula + niko[4]
                    cambio =  str(niko[4])
                    self.listatres.insert(END,cambio)

               self.listatres.insert(END,"Avanzado : "+str(acumula))                       
               self.txtca_ava.focus()

            else :
                messagebox.showinfo('Verifique  ','NO COINCIDE LA TABLA CON EL AREA '+cacar)
        
           
            
    def buscaav(self,evt):
        hecta = self.txtca_ava.get()
        try :
            
            if acumula + float(hecta) > hasv :
               orale=messagebox.askyesnocancel('Sobre pasado','S graba/continua N Corrige C cierra no graba')
            else :
               orale = True
               
            if orale :

                semxa = self.txtca_sem.get()
                cable = self.txtca_cab.get()
                
                #analiza=0
                avancpro.execute('insert into AVANCES (AV_SEM,AV_ARE,AV_LAB,AV_CAB,AV_HEC,origen,AV_FEC,AV_TRA) values (?,?,?,?,?,?,?,?)',[semxa,cargo,labor,cable,hecta,analiza,diasav,trabav])
                avancpro.commit()                                                                          
                #query=avancpro.execute("select seq from SQLITE_SEQUENCE WHERE name = 'AVANCES'")
                self.txtca_cab.delete(0,END)
                self.txtca_ava.delete(0,END)
                self.txtca_cab.focus()
            if orale == False :
               self.txtca_ava.focus()

            if orale == None :
                self.txtca_cab.delete(0,END)
                self.txtca_ava.delete(0,END)
                self.txtca_cab.focus()
 
        except ValueError:    
                nino = 0
            
    def capta(self):
            self.txtca_are.configure(state = 'normal')
            
            
            self.txtca_are.focus()
  
    def captb(self):
        self.txtca_tra.configure(state = 'normal')
        #self.txtca_tra.delete(0,END)
        self.actualentra()
        self.txtca_tra.focus()

    def capts(self):
        self.txtca_sem.configure(state = 'normal')
        self.txtca_sem.focus()


        
    def captc(self):
        self.txtca_fec.configure(state = 'normal')
        self.txtca_fec.focus()

    def captd(self):
        self.txtca_lab.configure(state = 'normal')
        self.txtca_lab.focus()

    def captf(self):
        
        self.txtca_car.configure(state = 'normal')
        self.txtca_car.focus()

    def capth(self):
        self.txtca_uni.configure(state = 'normal')
        self.txtca_uni.focus()

    def capti(self):
        self.txtca_cab.configure(state = 'normal')
        self.txtca_cab.focus()
      



    def captgraba(self):

        global sembu,analiza,cargo,labor,diasav,trabav
        # grabar todos los datos
        serie = 0
        for nik in puntos :
            if puntos[nik]==1 :
               serie = serie + 1
               
  
           
        if serie == 7 :
        
            enca=self.txtca_are.get()
            semx=self.txtca_sem.get()
            trab=self.txtca_tra.get()
            fech=self.txtca_fec.get()
            fech=fech + mespo
            labo=self.txtca_lab.get()
            carg=self.txtca_car.get()
            error = 1
            cant=float(self.txtca_uni.get())
            if error == 1 :
               perc = cant
               preu = puni
               cant = perc / preu
            else :   
               preu=puni

               if prd2=="DIA" :
                if cant>1:
                   cant=1
                
    
               if prd2=="Tardeo" :
                if cant>1.33:
                   cant=1.33



               
               perc=cant * preu
            if truco == "DESC" :
               if saldook < 0 :
                  #print ("no se puede ",saldook,perc)
                  messagebox.showinfo('ERRO DE DATOS ','NO SE PUEDE '+str(saldook))
               else :
                 basepro.execute('insert into mode (mo_enc,mo_tra,mo_fec,mo_lab,mo_car,mo_pun,mo_can,mo_gan,mo_sem) values (?,?,?,?,?,?,?,?,?)',   
                            [enca,trab,fech,labo,carg,preu,cant,perc,semx])
                 self.lista.delete(0,END)
                 messagebox.showinfo('muy bien   ','se cargo los DATOS ')
                  
            else :
                 #perc= cant * preu
        
                 
                 ocupo=self.lista.curselection()

                 
                 if ocupo :
                    
                    ocupo3=int(ocupo[0])

                    #ocupo3=ocupo[0]
                    #ocupo4=ocupo3
                  
                    
                    messagebox.showinfo('muy bien   ','se actualizaran las modificaciones ')
                    basepro.execute("update movi SET  mo_fec = ?, mo_lab = ? ,mo_car = ? , mo_pun = ?, mo_can = ?, mo_gan = ? where acceso = ? ",[fech,labo,carg,preu,cant,perc,ocupo4])
                    ocupo3=0                                                                                                      
                    
                    
                 else :   
                     basepro.execute('insert into movi (mo_enc,mo_tra,mo_fec,mo_lab,mo_car,mo_pun,mo_can,mo_gan,mo_sem) values (?,?,?,?,?,?,?,?,?)',   
                            [enca,trab,fech,labo,carg,preu,cant,perc,semx])
                     query=basepro.execute("select last_insert_rowid()")
                     diasav = fech
                     trabav = trab
                     cargo = self.txtca_car.get()
                     labor = self.txtca_lab.get()
                     for nani in query.fetchall():
                             #print "sin datso"  , nani         
                             analiza=nani[0]
                     
            
            basepro.commit()
            caare = self.txtca_tra.get()
            sembux = int(sembu) + 1
            sembu2 = int(sembu)
            nikeo =basepro.execute("select * from movi where mo_tra = '%s' and mo_sem >= '%s' and mo_sem<= '%s' " % (caare,sembu,str(sembux)))
               
            self.lista.configure(state="normal")
            gano = 0
            accesos=[]
            self.lista.delete(0,END)
            for row1 in nikeo.fetchall() :
                        cambio = "D-" + row1[2] + " $ " + str(row1[6])+ " L-"+str(row1[3])+ " C-"+str(row1[8])
                        recibe = str(row1[9])
                        accesos.append(recibe)
                        self.lista.insert(END,cambio)
                        premio = row1[6]
                        gano = gano + premio
                   
            self.lista.insert(END,"Semana "+str(gano))
            #self.txtca_tra.delete(0,END)
            
             
          
            #anula = int(caare)
            #self.txtca_tra.insert(END,str(anula))
            if truco =="DESC" :
                self.txtca_uni.delete(0,END)
            else :    
                #self.txtca_fec.delete(0,END)
                self.txtca_lab.delete(0,END)
                self.txtca_car.delete(0,END)
                self.txtca_uni.delete(0,END)
                self.txtca_tra.delete(0,END)    
            self.captb()
            
        else : 
           messagebox.showinfo('VERIFIQUE  ','NO ESTA TODOS LOS DATOS ')
        
        #basepro.commit()
        
    def buscapa(self,evt):
        paterno = self.txttr_pat.get()
        kia1=basepro.execute("select EM_PAT,EM_MAT,EM_NOM from Empl where em_pat like ? ", ('%'+paterno+'%',)) 
        #self.cursor.execute("select string from stringtable where string like ? and type = ?", 
        # ('%'+searchstr+'%', type)) 
        #for lia in kia.fetchall():
        #    print lia

    def buscama(self,evt):
        paterno = self.txttr_mat.get()
        kia2=basepro.execute("select EM_PAT,EM_MAT,EM_NOM from Empl where em_mat like ? ", ('%'+paterno+'%',)) 
        #self.cursor.execute("select string from stringtable where string like ? and type = ?", 
        # ('%'+searchstr+'%', type)) 
        #for lia in kia.fetchall():
        #    print lia

    def buscano(self,evt):
        encax = self.txttr_enc.get()
        pxaterno = self.txttr_pat.get()
        paterno=pxaterno.upper()
        mxaterno = self.txttr_mat.get()
        materno=mxaterno.upper()
        nxombre = self.txttr_nom.get()
        nombre = nxombre.upper()
        kia3=basepro.execute("select * from Empl where em_nom like ?  and em_pat like ? and em_mat like ?", ('%'+nombre+'%','%'+paterno+'%','%'+materno+'%',)) 
        #self.cursor.execute("select string from stringtable where string like ? and type = ?", 
        # ('%'+searchstr+'%', type)) 
        #for lia in kia.fetchall():
        #    print lia
        paternx = 0
        for nume3 in kia3.fetchall() :
            if paterno == nume3[2] and materno == nume3[3] and nombre == nume3[1] :
               paternx = 1
               ingreso = nume3[0]
           
            # nume3
            
        if paternx > 0:
           self.txttr_fin.configure(state='normal',textvariable = txi)
           self.txttr_fin.insert(END,ingreso)
           self.trabne()
           
        else :
           self.trabf()
           
    def trab1(self):
        self.trablimpia()
        self.txttr_enc.configure(state='normal')
        self.txttr_enc.focus()

    def trab2(self):
        global truco
        self.trablimpia()
        self.txttr_fol.configure(state='normal')
        self.txttr_fol.focus()
        truco="CATAT"

    def trabne(self):
        messagebox.showinfo('ERROR: VERIFIQUE  ','TENEMOS UNA PERSONA  ')
        self.txttr_fin.configure(state='disabled')
        
    def trabf(self):
        self.txttr_fin.icursor(0)
        self.txttr_fin.configure(state='normal')
        self.txttr_fol.configure(state='normal')
        self.txttr_rfc.configure(state='normal') 
        self.gbutton.configure(state='normal')

        
        #self.txttr_fin.insert(0,str(datetime.now()))
        variablex= time.strftime("%d%m%Y")
        self.txttr_fin.insert(0,variablex)
        self.txttr_fin.focus()
        


    def trabp(self):
        self.txttr_pat.configure(state="normal" )
        self.txttr_mat.configure(state="normal")
        self.txttr_nom.configure(state="normal")

    def trabg4(self):
        
         if truco=="LABO" :
            trenc=self.txttr_enc.get()
            trtla=self.txtla_cla.get()
            trnom=self.txtla_nom.get()
            truni=self.txtla_uni.get()
            trpre=self.txtla_pre.get()
            trcon=self.txtla_con.get()
            trcos=self.txtla_cos.get()
            if pagosx==0 :
               basepro.execute('insert into labo (la_cla,la_nom,la_uni,la_pre,la_con,la_bsc,la_tip) values (?,?,?,?,?,?,?)',   
                            [trtla,trnom,truni,trpre,trcon,trcos,trenc])
               
            if pagosx==1 :
               basepro.execute("update labo SET la_nom = ? , la_uni = ? , la_pre = ?, la_con = ? ,la_bsc = ? , la_tip = ? where la_cla = ? ",(trnom,truni,trpre,trcon,trcos,trenc,trtla))
            self.trablimpia()
               

         else :
             
             if truco=="CATAT" :
                encamo=self.txttr_enc.get()
                rfcmov=self.txttr_rfc.get()
                clave=self.txttr_fol.get()
                basepro.execute("update empl SET em_rfc = ? , em_rep = ? where em_cla = ? ",(rfcmov,encamo,clave))
                self.trablimpia()
             else :   
                referente = 1
                paterno = self.txttr_pat.get()
                materno = self.txttr_mat.get()
                nombre  = self.txttr_nom.get()
                cp = paterno[0:1].upper()
                cm = materno[0:1].upper()
                if referente == 1 :
                   
                    
                    kia3=basepro.execute("select em_num,em_nom from Empl where em_le1 like ? and em_le2 like ?", ('%'+cp+'%','%'+cm+'%',)) 
                    ultimo=0
                    for race in kia3.fetchall():
                        ultimo = int(race[0])
                        # race
                    ultimo = ultimo + 1
                    # ultimo
                    nuevo = str("%02d" % ultimo)
                    clave=cp + cm + nuevo
                    ingreso  = self.txttr_fin.get()
                    nom=nombre.upper()
                    pat=paterno.upper()
                    mat=materno.upper()
                    rep=self.txttr_enc.get()
                    self.txttr_fol.configure(state="normal")
                    
                    self.txttr_fol.insert(0,clave)
                    basepro.execute('insert into empl (em_cla,em_nom,em_pat,em_mat,em_ing,em_rep,em_num,em_le1,em_le2) values (?,?,?,?,?,?,?,?,?)' ,   
                                        [clave,nom,pat,mat,ingreso,rep,ultimo,cp,cm])
                else :
                    kia3=basepro.execute("select em_num,em_nom from Empl  " )
                    ultimo=0
                    for race in kia3.fetchall():
                        ultimo = race[0]
                        # race
                    ultimo = int(ultimo) + 1
                    nuevo = str("%04d" % ultimo)
                    clave=nuevo
                    ingreso  = self.txttr_fin.get()
                    nom=nombre.upper()
                    pat=paterno.upper()
                    mat=materno.upper()
                    rep=self.txttr_enc.get()
                    self.txttr_fol.configure(state="normal")
                    self.txttr_fol.insert(0,clave)
                    basepro.execute('insert into empl (em_cla,em_nom,em_pat,em_mat,em_ing,em_rep,em_num,em_le1,em_le2) values (?,?,?,?,?,?,?,?,?)' ,   
                                        [clave,nom,pat,mat,ingreso,rep,ultimo,cp,cm])
  
    

                messagebox.showinfo(nom+pat+mat,'folio '+clave)  
                self.gbutton.configure(state='disabled')
                
                self.trablimpia()
         basepro.commit()
         self.actualiza()
         
    def trablimpia(self):
        #self.trabe()
        if truco=="LABO":
            self.txttr_enc.delete(0,END)
            self.txtla_cla.delete(0,END)
            self.txtla_nom.delete(0,END)
            self.txtla_uni.delete(0,END)
            self.txtla_pre.delete(0,END)
            self.txtla_con.delete(0,END)
            self.txtla_cos.delete(0,END)
            
            self.txttr_enc.configure(state='disabled')
            self.txtla_cla.configure(state='disabled')
            self.txtla_nom.configure(state='disabled')
            self.txtla_uni.configure(state='disabled')
            self.txtla_pre.configure(state='disabled')
            self.txtla_con.configure(state='disabled')
            self.txtla_cos.configure(state='disabled')
           
        else :
            

            
            self.txttr_enc.delete(0,END)
            self.txttr_pat.delete(0,END)
            self.txttr_mat.delete(0,END)
            self.txttr_nom.delete(0,END)
            self.txttr_fin.delete(0,END)

            self.txttr_rfc.delete(0,END)
            self.txttr_fol.delete(0,END)
       
            self.txttr_enc.configure(state='disabled')
            self.txttr_pat.configure(state='disabled')
            self.txttr_mat.configure(state='disabled')
            self.txttr_nom.configure(state='disabled')
            self.txttr_fin.configure(state='disabled')
            self.txttr_fol.configure(state='disabled')
            self.txttr_rfc.configure(state='disabled')

    def trabe(self):
        if truco == "LABO":
            self.txttr_enc.configure(state='normal')
            self.txtla_cla.configure(state='normal')
            self.txtla_nom.configure(state='normal')
            self.txtla_uni.configure(state='normal')
            self.txtla_pre.configure(state='normal')
            self.txtla_con.configure(state='normal')
            self.txtla_cos.configure(state='normal')
        else :
      
            self.txttr_enc.configure(state='normal')
            self.txttr_pat.configure(state='normal')
            self.txttr_mat.configure(state='normal')
            self.txttr_nom.configure(state='normal')
            self.txttr_fin.configure(state='normal')
            self.txttr_rfc.configure(state='normal')

    def trabe2(self):

        self.txttr_pat.configure(state='disabled')
        self.txttr_mat.configure(state='disabled')
        self.txttr_nom.configure(state='disabled')
        self.txttr_fin.configure(state='disabled')
        self.txttr_fol.configure(state='disabled')
        

        
       
    def trab(self):
        global truco,puntos
        puntos=[0,0,0,0,0,0,0]
        truco="TRAB"
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        txi = StringVar()
        txi.set('')
        pagosm = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
          
        root2.focus_set()
        root2.grab_set()
        
        root2.geometry("450x400+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        root2.title("TABLA DE TRABAJADORES "+carp3)
        lblenc = Label(root2,text=" Encargado : ",font=("Arial ",16))
        lblenc.place(x=20,y=20)
        lblpat = Label(root2,text=" Paterno : ",font=("Arial ",16))
        lblpat.place(x=20,y=50)
        lblmat = Label(root2,text=" Materno : ",font=("Arial ",16))
        lblmat.place(x=20,y=80)
        lblnom = Label(root2,text=" Nombres : ",font=("Arial ",16))
        lblnom.place(x=20,y=110)
        lblfin = Label(root2,text=" Ingreso : ",font=("Arial ",16))
        lblfin.place(x=20,y=140)

        lblfol = Label(root2,text=" Folio   : ",font=("Arial ",16))
        lblfol.place(x=20,y=170)

        lblrfc = Label(root2,text=" Rfc     : ",font=("Arial ",16))
        lblrfc.place(x=20,y=200)

        lblmx = Label(root2,text="Enc :",font=("Arial ",16))
        self.lblmyn = Label(root2,font=("Arial ",16))

        
        self.lblmxn = Label(root2,font=("Arial ",12))

        self.txttr_enc = Entry(root2,width=4,state='disabled',font=("Arial ",12))
        self.txttr_pat = Entry(root2,width=25,state='disabled',font=("Arial ",12))
        self.txttr_mat = Entry(root2,width=25,state='disabled',font=("Arial ",12))
        self.txttr_nom = Entry(root2,width=25,state='disabled',font=("Arial ",12))
        self.txttr_fin = Entry(root2,width=12,state='disabled',textvariable=txi,font=("Arial ",12))
        self.txttr_fol = Entry(root2,width=25,state='disabled',font=("Arial ",12))
        self.txttr_rfc = Entry(root2,width=25,state='disabled',font=("Arial ",12))

        self.txttr_enc.place(x=150,y=20)
        self.txttr_pat.place(x=150,y=50)
        self.txttr_mat.place(x=150,y=80)
        self.txttr_nom.place(x=150,y=110)
        self.txttr_fin.place(x=150,y=140)
        self.txttr_fol.place(x=150,y=170)
        self.txttr_rfc.place(x=150,y=200)

        self.txttr_enc.bind("<Return>",self.buscae)
        self.txttr_pat.bind("<Return>",self.buscapa)
        self.txttr_mat.bind("<Return>",self.buscama)
        self.txttr_nom.bind("<Return>",self.buscano)
        self.txttr_fol.bind("<Return>",self.buscat)
        
        nbutton = Button(root2,text="Nuevo",fg="blue",command=self.trab1)
        #nbutton.grid(column = 0,row = 13 )
        nbutton.place(x=50+10,y=230)
        ebutton = Button(root2,text="Editar",fg="green",command=self.trab2)
        ebutton.place(x=50+80,y=230)
        #bbutton = Button(root2,text="Eliminar",fg="red",command=self.pago3)
        #bbutton.place(x=50+150,y=230)
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.place(x=50+220,y=230)
        self.gbutton = Button(root2,text="Graba",fg="black",command=self.trabg4)
        self.gbutton.place(x=50+150,y=230)
        self.gbutton.configure(state="disabled")

        #fbutton = Button(root2,text="Busqueda codigos ",fg="black",command=self.buscacodi)
        #fbutton.place(x=50+150+130,y=230)
        #fbutton.configure(state="normal")


        
        self.lista = Listbox(root2,height=6,width=50)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista.configure(yscrollcommand=self.scrollbar.set,state='disabled')


        self.lista.configure(state="normal")
        gano = 0
        self.lista.delete(0,END)
        niko =basepro.execute("select * from empl" )
         
        for row1 in niko.fetchall() :
                    cambio = row1[0] + " " + row1[1] + " " + row1[2] + " " + row1[3]
                    self.lista.insert(END,cambio)
                 
        self.lista.place(x=50, y = 260)    
        self.actualiza()


    def labo(self):
        global truco,puntos
        puntos=[0,0,0,0,0,0,0]
        truco="LABO"
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        txi = StringVar()
        txi.set('')
        pagosm = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
          
        root2.focus_set()
        root2.grab_set()
        
        root2.geometry("450x500+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        root2.title("CATALOGO DE LABORES Y PRECIOS "+carp3)
        self.lblenc = Label(root2,text=" TIPO DE LABOR : ",font=("Arial ",16))
        self.lblenc.place(x=20,y=20)
        lblpat = Label(root2,text=" CLAVE : ",font=("Arial ",16))
        lblpat.place(x=20,y=50)
        lblmat = Label(root2,text=" NOMBRE : ",font=("Arial ",16))
        lblmat.place(x=20,y=80)
        lblnom = Label(root2,text=" UNIDAD : ",font=("Arial ",16))
        lblnom.place(x=20,y=110)
        lblfin = Label(root2,text=" PRECIO : ",font=("Arial ",16))
        lblfin.place(x=20,y=140)

        lblfol = Label(root2,text=" CONTABLE : ",font=("Arial ",16))
        lblfol.place(x=20,y=170)

        lblrfc = Label(root2,text=" COSTEO (VFA): ",font=("Arial ",16))
        lblrfc.place(x=20,y=200)

        lblmx = Label(root2,text="Enc :",font=("Arial ",16))
        self.lblmyn = Label(root2,font=("Arial ",16))

        
        self.lblmxn = Label(root2,font=("Arial ",12))

        self.txttr_enc = Entry(root2,width=4,state='disabled',font=("Arial ",12))
        self.txtla_cla = Entry(root2,width=4,state='disabled',font=("Arial ",12))
        self.txtla_nom = Entry(root2,width=25,state='disabled',font=("Arial ",12))
        self.txtla_uni = Entry(root2,width=25,state='disabled',font=("Arial ",12))
        self.txtla_pre = Entry(root2,width=12,state='disabled',textvariable=txi,font=("Arial ",12))
        self.txtla_con = Entry(root2,width=25,state='disabled',font=("Arial ",12))
        self.txtla_cos = Entry(root2,width=25,state='disabled',font=("Arial ",12))
        #'txttr_enc'
        self.txttr_enc.place(x=200,y=20)
        self.txtla_cla.place(x=150,y=50)
        self.txtla_nom.place(x=150,y=80)
        self.txtla_uni.place(x=150,y=110)
        self.txtla_pre.place(x=150,y=140)
        self.txtla_con.place(x=150,y=170)
        self.txtla_cos.place(x=150,y=200)

        self.txttr_enc.bind("<Return>",self.buscatipo)
        self.txtla_cla.bind("<Return>",self.buscal2)
        #self.txttr_mat.bind("<Return>",self.buscama)
        #self.txttr_nom.bind("<Return>",self.buscano)
        #self.txttr_fol.bind("<Return>",self.buscat)
        
        nbutton = Button(root2,text="Nuevo",fg="blue",command=self.labo1)
        #nbutton.grid(column = 0,row = 13 )
        nbutton.place(x=50+10,y=230)
        ebutton = Button(root2,text="Editar",fg="green",command=self.labo2)
        ebutton.place(x=50+80,y=230)
        #bbutton = Button(root2,text="Eliminar",fg="red",command=self.pago3)
        #bbutton.place(x=50+150,y=230)
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.place(x=50+220,y=230)
        self.gbutton = Button(root2,text="Graba",fg="black",command=self.trabg4)
        self.gbutton.place(x=50+150,y=230)
        self.gbutton.configure(state="disabled")
        truco = "LABO"

        self.lista = Listbox(root2,height=6,width=50)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista.configure(yscrollcommand=self.scrollbar.set,state='disabled')

        self.actualiza()
        self.lista.configure(state="normal")
        gano = 0
        self.lista.delete(0,END)
        niko =basepro.execute("select * from labo order by la_tip,la_cla" )
         
        for row1 in niko.fetchall() :
                    cambio = str(row1[0]) + " " + row1[1] + " " + row1[2] + " " + str(row1[3])
                    self.lista.insert(END,cambio)
                 
        self.lista.place(x=50, y = 260)    


   
  
        
    def buscal2(self,evt):
        
        global vuelta,puni
        calabx = self.txtla_cla.get()
        calab = int(calabx)
        try :
            niko =basepro.execute("select * from LABO where la_cla = '%s' " % (calab))
            si =1
            #self.zelimpia()
            for nina in niko.fetchall():
                letra1=nina[0]
                letra2=nina[1]
                letra3=nina[2]
                letra4=nina[3]
                letra5=nina[4]
                letra6=nina[5]
                okletra=nina[1]
                vuelta = nina[3]
                si = si + 1
            
            if si == 1:
               #print si,pagosx
               if pagosx==0 :
                   # "correcto es nuevo :"
                   self.zelimpia()
                   self.txtla_cla.configure(state="disabled")
                   self.gbutton.configure(state="normal")
                   self.txtla_nom.focus()
               
            else :
               if pagosx==1:
                  # "es edicion"
                  self.zelimpia()
                  #self.txttr_fol.insert(0,letra1)
                  # self.txtca_fec.delete(0,END)
                  self.txtla_nom.delete(0,END)
                  self.txtla_nom.insert(0,letra2)

                  self.txtla_uni.delete(0,END)
                  self.txtla_uni.insert(0,letra3)

                  self.txtla_pre.delete(0,END)
                  self.txtla_pre.insert(0,letra4)

                  self.txtla_con.delete(0,END)
                  self.txtla_con.insert(0,letra5)
                  
                  self.txtla_cos.delete(0,END)
                  self.txtla_cos.insert(0,letra6)
                  self.gbutton.configure(state="normal")
                  self.txtla_nom.focus()            
               
                   
               
        except sqlite3.OperationalError as error:    
           print ('problemas con la db')

    def zelimpia(self):
        self.txtla_nom.configure(state='normal')
        self.txtla_uni.configure(state='normal')
        self.txtla_pre.configure(state='normal')
        self.txtla_con.configure(state='normal')
        self.txtla_cos.configure(state='normal')

 
        
    def yelimpia(self):
        self.txttr_enc.configure(state='normal')
        
    def labo1(self):
        global pagosx
        pagosx=0
        self.yelimpia()        
        self.txttr_enc.focus()
        
    def labo2(self):
        global pagosx
        pagosx=1
        self.yelimpia()
        self.txttr_enc.focus()
        
    def onselect(self,evt):
        global ocupo4
        ocupo=self.lista.curselection()
        ocupo3=ocupo[0]
        ocupo4=accesos[ocupo3]
        ocupo2=self.lista.get(ocupo[0])
        #ocupo3=self.lista.activate()
        #listbox1.get(self.listbox1.curselection()[0])
        #print ocupo," ",ocupo2," ",ocupo3,ocupo4
        nikeo =basepro.execute("select * from movi where acceso = '%s' " % (ocupo4))
        datoslo=nikeo.fetchone()
        feccax = datoslo[2]
        hi = 0
        ho=""
        while hi < len(feccax)+1 :
            letra = feccax[hi:hi+1]
            if letra == "/" :
               hi = len(feccax)+2
            else :
               ho = ho + letra
            hi = hi + 1
        fecca = ho
            
        

        
        lab=datoslo[3]
        car=datoslo[8]
        uni=datoslo[5]
        self.txtca_fec.configure(state = 'normal')
        self.txtca_lab.configure(state = 'normal')
        self.txtca_car.configure(state = 'normal')
        self.txtca_uni.configure(state = 'normal')
        self.txtca_fec.delete(0,END)
        self.txtca_fec.insert(1,fecca)
        self.txtca_lab.delete(0,END)
        self.txtca_lab.insert(1,lab)
        self.txtca_car.delete(0,END)
        self.txtca_car.insert(1,car)
        self.txtca_uni.delete(0,END)
        self.txtca_uni.insert(1,uni)
        

        #    self.captb()

        
    def buscacodi(self):
        # " buscacodi "
        codigolo=self.txtca_tra.get()
        # codigolo
        
        vaca = "-"
        toro = codigolo.find(vaca)
        nino = len(codigolo)
        if toro > 0 :
           cp = codigolo.upper()
           cx = cp[:toro]
           cm = cp[toro+1:nino+1]
           cp = cm
           
        else :
           cx = codigolo.upper()
           cm = codigolo.upper()
           cp = codigolo.upper()
           
        print (cx,cp,cm)   
        self.lista2.configure(state="normal")
        kia3=basepro.execute("select em_cla,em_pat,em_mat,em_nom from Empl where em_pat like ? or em_mat like ? or em_nom like ? ", ('%'+cp+'%','%'+cm+'%','%'+cx+'%',)) 
        self.lista2.delete(0,END)
        for row1 in kia3.fetchall() :
                    cambio = row1[0] + " " + row1[1] + " " + row1[2]+ " " + row1[3]
                    self.lista2.insert(END,cambio)
               
        self.lista2.place(x=20, y = 270)    

    def buscaswitch(self):
        codigolo=self.txtca_tra.get()
        origen = codigolo[:4]
        destino = codigolo[5:9]
        sembu = self.txtca_sem.get()
        basepro.execute("update movi SET  mo_tra = ? where mo_tra = ? and mo_sem = ?",[destino,origen,sembu])
        messagebox.showinfo('ACTUALIZADO  ','CORRECTO  ')            
        
        print (origen,destino)

    def capt1(self):
        global pagosm,pagosx,vuelta,puni,puntos,fecha,truco,diasuma,diadest,prd,prd2
        prd=""
        prd2=""
        diasuma=0
        truco=""
        formato = "%d/%m/%y"
        puntos=[0,0,0,0,0,0,0,0]
        vuelta = 0
        tx=0
        puni = 0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        
        pagosm = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
          
        root2.focus_set()
        root2.grab_set()
        
        root2.geometry("800x500+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        fbutton = Button(root2,text="Letras-Busqueda Trabajadores ",fg="black",command=self.buscacodi)
        fbutton.grid(column = 4,row = 7 )
        xbutton = Button(root2,text="Switch",fg="black",command=self.buscaswitch)
        xbutton.grid(column = 5,row = 7 )      
                        
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.grid(column = 3,row = 7 )
       
        lblmx = Label(root2,text="Enc :",font=("Arial ",16))
        self.lblmxn = Label(root2,font=("Arial ",12))

        lblmyy = Label(root2,text=" Sem ",font=("Arial ",16))           
        lblmy = Label(root2,text=" TRABAJADOR ",font=("Arial ",16))
        self.lblmyn = Label(root2,font=("Arial ",12))
        lblmx.place(x=20,y=60)
        self.lblmxn.place(x=20,y=90)
        self.lblmyn.place(x=190,y=90)
        self.txtca_are = Entry(root2,width=4,state='disabled',font=("Arial ",12))
        self.txtca_are.bind("<Return>",self.buscae)
    


        self.txtca_sem = Entry(root2,width=2,state='disabled',font=("Arial ",12))
        self.txtca_sem.bind("<Return>",self.buscasem)


        self.txtca_tra = Entry(root2,width=10,state='disabled',font=("Arial ",12))
        self.txtca_are.place(x = 100 , y = 60)
        self.txtca_tra.bind("<Return>",self.buscat)
        #grid(column = 1, row = 1 )
        lblmyy.place(x=150,y=60)
        lblmy.place(x=200,y=60)
        self.txtca_tra.place(x = 395 , y = 60)
        self.txtca_sem.place(x = 150 ,y = 90)
        #grid(column = 0, row = 1 )
 
             
        self.txtca_fec = Entry(root2,width=10,state='disabled')
        self.txtca_fec.bind("<Return>",self.buscaf)
        self.txtca_lab = Entry(root2,width=10,state='disabled')
        self.txtca_lab.bind("<Return>",self.buscal)
        self.lbllab = Label(root2,font=("Arial ",12))
        
        
        self.txtca_cab = Entry(root2,width=5,state='disabled')
        self.txtca_cab.bind("<Return>",self.buscact)
        self.lblcab = Label(root2,font=("Arial ",12))
        
        self.txtca_car = Entry(root2,width=10,state='disabled')
        self.txtca_car.bind("<Return>",self.buscaa)
        self.lblcar = Label(root2,font=("Arial ",12))
        
        self.txtca_ava = Entry(root2,width=5,state='disabled')
        self.txtca_ava.bind("<Return>",self.buscaav)
     

        self.txtca_uni = Entry(root2,width=10,state='disabled')
        self.txtca_uni.bind("<Return>",self.buscau)
        self.lbluni = Label(root2,font=("Arial ",12))
        
        self.txtca_gan = Entry(root2,width=10,state='disabled')
        self.lblgan = Label(root2,font=("Arial ",12))
        
        self.lblnf = Label(root2,text=" Dia ",font=("Arial ",16),width=5)
        self.lblnf.place(x=20, y = 120)
        self.txtca_fec.place(x = 25 , y = 160)      

        lblnl = Label(root2,text=" Labor ",font=("Arial ",16))
        lblnl.place(x=90, y = 120)
        self.txtca_lab.place(x = 95 , y = 160)      
        self.lbllab.place(x=95,y=190)
      
        
        lblnx = Label(root2,text=" cargo ",font=("Arial ",16))
        lblnx.place(x=160, y = 120)
        self.txtca_car.place(x = 165 , y = 160)      
        self.lblcar.place(x=365,y=190)

        self.txtlblnc = Label(root2,text=" cable ",font=("Arial ",16))
        self.txtlblnc.place(x=365, y = 120)
        self.txtca_cab.place(x = 375 , y = 160)      
        self.lblcab.place(x=450,y=190)
        
        lblna = Label(root2,text=" avance ",font=("Arial ",16))
        lblna.place(x=430, y = 120)
        self.txtca_ava.place(x = 435 , y = 160)      
        
        lblns = Label(root2,text=" Unidades ",font=("Arial ",16))
        lblns.place(x=230, y = 120)
        self.txtca_uni.place(x = 235 , y = 160)      
        self.lbluni.place(x=230,y=190)

        
        lblng = Label(root2,text=" Gano ",font=("Arial ",16))
        lblng.place(x=300, y = 120)            
        self.txtca_gan.place(x = 305 , y = 160)      
        self.lblgan.place(x=300,y=305)
       
        root2.deiconify()
        root2.title("CAPTURA DIARIA DE LABORES "+carp3)
        #txten_cla.configure(state='enabled')
        self.txtca_are.configure(state='normal')
        self.lista = Listbox(root2,height=10,width=30)

        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista.configure(yscrollcommand=self.scrollbar.set,state='disabled')
        self.lista.bind('<Double-1>', self.onselect)

        self.lista2 = Listbox(root2,height=10,width=30)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista2.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista2.configure(yscrollcommand=self.scrollbar.set,state='normal')
        #self.lista2.bind('<Double-1>', self.onselect)
        self.lista2.place(x=5,y=250)
         
        self.listados = Listbox(root2,height=10,width=25)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.listados.yview)                                   
        #self.scrollbar.pack(side="right")
        self.listados.configure(yscrollcommand=self.scrollbar.set,state='normal')
        #self.lista2.bind('<Double-1>', self.onselect)
        self.listados.place(x=540,y=250)

        self.listatres = Listbox(root2,height=10,width=20)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.listatres.yview)                                   
        #self.scrollbar.pack(side="right")
        self.listatres.configure(yscrollcommand=self.scrollbar.set,state='normal')
        #self.lista2.bind('<Double-1>', self.onselect)
        self.listatres.place(x=400,y=250)



        self.txtca_are.focus()
        root2.wait_window(root2)
            

    def descu(self):
       
        global pagosm,pagosx,vuelta,puni,puntos,fecha,truco,saldook,sembu,caare
        truco="DESC"
        formato = "%d/%m/%y"
        puntos=[0,0,0,0,0,0,0,0]
        vuelta = 0
        tx=0
        puni = 0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        
        pagosm = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
          
        root2.focus_set()
        root2.grab_set()
        
        root2.geometry("700x500+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        
                        
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.grid(column = 3,row = 7 )
       
        lblmx = Label(root2,text="Enc :",font=("Arial ",16))
        self.lblmxn = Label(root2,font=("Arial ",12))

        lblmyy = Label(root2,text=" Sem ",font=("Arial ",16))           
        lblmy = Label(root2,text=" TRABAJADOR ",font=("Arial ",16))
        self.lblmyn = Label(root2,font=("Arial ",12))
        lblmx.place(x=20,y=60)
        self.lblmxn.place(x=20,y=90)
        self.lblmyn.place(x=190,y=90)
        self.txtca_are = Entry(root2,width=4,state='disabled',font=("Arial ",12))
        self.txtca_are.bind("<Return>",self.buscae)
    
       
        self.txtca_sem = Entry(root2,width=2,state='disabled',font=("Arial ",12))
        self.txtca_sem.bind("<Return>",self.buscasem)


        self.txtca_tra = Entry(root2,width=10,state='disabled',font=("Arial ",12))
        self.txtca_are.place(x = 100 , y = 60)
        self.txtca_tra.bind("<Return>",self.buscat)
        #grid(column = 1, row = 1 )
        lblmyy.place(x=150,y=60)
        lblmy.place(x=200,y=60)
        self.txtca_tra.place(x = 395 , y = 60)
        self.txtca_sem.place(x = 150 ,y = 90)
        #grid(column = 0, row = 1 )

        self.lblnf = Label(root2,text=" Dia ",font=("Arial ",16))
        self.lblnf.place(x=20, y = 120)
   
            
        self.txtca_fec = Entry(root2,width=10,state='disabled')
        self.txtca_fec.bind("<Return>",self.buscaf)
        self.txtca_lab = Entry(root2,width=10,state='disabled')
        self.txtca_lab.bind("<Return>",self.buscal)
        self.lbllab = Label(root2,font=("Arial ",12))
        
        
        self.txtca_cab = Entry(root2,width=10,state='disabled')
        
        self.txtca_car = Entry(root2,width=10,state='disabled')
        self.txtca_car.bind("<Return>",self.buscaa)
        self.lblcar = Label(root2,font=("Arial ",12))
        
        self.txtca_ava = Entry(root2,width=10,state='disabled')
        self.txtca_uni = Entry(root2,width=10,state='disabled')
        self.txtca_uni.bind("<Return>",self.buscau)
        self.lbluni = Label(root2,font=("Arial ",12))
        
        self.txtca_gan = Entry(root2,width=10,state='disabled')
        self.lblgan = Label(root2,font=("Arial ",12))
        
        lblnf = Label(root2,text=" Dia ",font=("Arial ",16))
        lblnf.place(x=20, y = 120)
        self.txtca_fec.place(x = 25 , y = 160)      

        lblnl = Label(root2,text=" Labor ",font=("Arial ",16))
        lblnl.place(x=90, y = 120)
        self.txtca_lab.place(x = 95 , y = 160)      
        self.lbllab.place(x=95,y=190)
      
        
        lblnx = Label(root2,text=" cargo ",font=("Arial ",16))
        lblnx.place(x=230, y = 120)
        self.txtca_car.place(x = 235 , y = 160)      
        self.lblcar.place(x=230,y=190)

        
       
        lblns = Label(root2,text=" cantidad ",font=("Arial ",16))
        lblns.place(x=390, y = 120)
        self.txtca_uni.place(x = 395 , y = 160)      
        self.lbluni.place(x=390,y=190)

        
        lblng = Label(root2,text=" Descuento ",font=("Arial ",16))
        lblng.place(x=490, y = 120)            
        self.txtca_gan.place(x = 495 , y = 160)      
        self.lblgan.place(x=495,y=190)
       
        root2.deiconify()
        root2.title("CAPTURA DE DESCUENTOS DE LABORES "+carp3)
        #txten_cla.configure(state='enabled')
        self.txtca_are.configure(state='normal')
        self.lista = Listbox(root2,height=10,width=35)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista.configure(yscrollcommand=self.scrollbar.set,state='disabled')

        self.lista2 = Listbox(root2,height=10,width=35)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista2.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista2.configure(yscrollcommand=self.scrollbar.set,state='normal')
        #self.lista2.bind('<Double-1>', self.onselect)
        self.lista2.place(x=5,y=220)



        self.txtca_are.focus()
        root2.wait_window(root2)
    

    def listaa(self):
        global doc,y,reposn,enc,pagina
        sembu = self.txtca_sem.get()
        sembu2 = int(sembu)
        sembux = sembu2+1
        nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),EMPL.EM_NOM,empl.em_pat,empl.em_mat,EMPL.em_rep  from movi inner join empl on empl.em_cla = movi.mo_tra where mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_TRA order by mo_tra " % (sembu,sembux))
        salida="/LISTASOKsb/"+str(carpeta)+"/REPORTE/exptxt/anual"+sembu+str(sembux)
        salifi=open('%s.csv' % salida,'w')

        for carta in nikeo.fetchall() :
            emplea=carta[0]
            niked =basepro.execute("select * from movi where mo_tra = '%s' " % (emplea))
            cator= []
            for cat in range(0,27):
                cator.append(str(cat))
            for contesta in niked.fetchall():
                movien = contesta[7]
                cator[movien]="  "
            
            
            salifi.write(emplea+","+cator[1]+","+cator[2]+","+cator[3]+","+cator[4]+","+cator[5]+","+cator[6]+","+cator[7]+","+cator[8]+","+cator[9]+","+cator[10]+",")                        
            salifi.write(cator[11]+","+cator[12]+","+cator[13]+","+cator[14]+","+cator[15]+","+cator[16]+","+cator[17]+","+cator[18]+","+cator[19]+","+cator[20]+","+cator[21]+","+cator[22]+","+cator[23]+","+cator[24])                        

            salifi.write("\n") 
            #salifi.write(row1[0]+","+row1[2]+","+row1[3]+","+row1[4]+","+str(row1[1])+","+row1[5])
            #salifi.write("\n")  
        salifi.close       
 
    



        
        
    def lista(self):
        global letra,renglon,ryas,sembu,sembux,reposc,reposn,reposg,unica,repagoc,repagon,tablita,ntablita,pagaletra
        reposc = []
        reposn = []
        reposg = []
        niko =basepro.execute("select * from repo order by re_cla " )
        for repo1 in niko.fetchall():
            reposc.append(repo1[0])
            reposn.append(repo1[1])
            reposg.append(repo1[3])
            
        repagoc = []
        repagon = []
        nikol =basepro.execute("select * from pago order by pa_cla " )
        
        for repo2 in nikol.fetchall():
            
            repagoc.append(repo2[0])
            repagon.append(repo2[1])
            tablita = repo2[0]
            ntablita = repo2[1]
            sembu = self.txtca_sem.get()
            sembux = int(sembu) + 1
            gratifica = self.txtca_anu.get()
            renglon=20
            unica=0
            restadi = int(sembu)%2
            if gratifica == "S" :
                ## TODO CON EL AGUINALDO
                
                nigratifica = 0
            else :    
                sigue="nada"
                
            pagaletra="semanas :"+sembu+ "-"+str(sembux) 
            ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/lista"+str(tablita)+sembu+str(sembux)+"c.pdf"
            self.listaok()
            renglon=60
            ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/lista"+str(tablita)+sembu+str(sembux)+"h.pdf"
            self.listaok()
            renglon=80
            ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/lista"+str(tablita)+sembu+str(sembux)+"e.pdf"
            self.listaoke()
            renglon=25
            ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/lista"+str(tablita)+sembu+str(sembux)+"r.pdf"
            self.listaok()
            unica=1
            renglon=20
            ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/lista"+str(tablita)+sembu+"u.pdf"
            #self.lista1()

        messagebox.showinfo('INFORMACION ENVIADA A PDF ','/LISTASOKsb/REPORTE/')     
            #renglon=60
            #()


    def encabeza2(self) :
                   global y,pagina
                   doc.drawString( 5, 730 , 'Clave')
                   doc.drawString( 45, 730 , '  --- Nombre del Trabajador ---')
                   doc.drawString( 250, 730 , '---Percepciones')
                   doc.drawString( 325, 730 , '--Deducciones')
                   doc.drawString( 400, 730 , '---otras Ded')
                   doc.drawString( 475, 730 , '-Neto a pagar')
                   doc.drawString( 525, 730 , '    firma/huella')
                   try :
                      name = reposn[int(enc)-1]
                      pagina = pagina + 1
                   except :
                       nadacero=0
                   #doc.drawString( 05, 710 , name)
                   y = 700
                   if unica == 0 :
                       doc.drawString( 470, 740 , 'semana '+str(sembu)+' -- '+str(sembux))
                   else :
                       doc.drawString( 470, 740 , 'semana '+str(sembu))
                   
                   doc.drawString( 570, 740 , 'pag :'+str(pagina))
                   y = 700


        
    def encabeza(self) :
        global y
        if y== 0 :
            nulasx = 0
            #print "primera"
        else :    
            doc.showPage()
            doc.setFont("Times-Roman",10)
            doc.drawString( 200, 760 , 'EMPRESAS EN PRUEBA VERSION 1.0 ')
            doc.drawString( 5, 750 , 'CENTRAL ORIENTE 30')
            doc.drawString( 250, 750 , 'TAPACHULA CHIAPAS MEX')
            
            y=730

        
    def encabeza3(self) :
            doc.setFont("Times-Roman",14)
            doc.drawString( 200, 760 , carp4 )
            doc.drawString( 5, 745 , carp3)
            doc.drawString( 350, 745 , carp5)
            doc.setFillColor(blue)     
            doc.drawString( 200, 725 , "NO PRESUPUESTO")
            doc.setFillColor(orange)     
            doc.drawString( 300, 725 , "      BAJO")
            doc.setFillColor(green)     
            doc.drawString( 400, 725 , "     BUENO")
            doc.setFillColor(red)     
            doc.drawString( 500, 725 , "      ALTO")
            doc.setFillColor(black)
            
            
            
 
    def listaokemp(self):
            doc.setFont("Times-Roman",12)
            doc.drawString( 200, 760 , carp4 )
            doc.drawString( 5, 745 , carp3)
            doc.drawString( 370, 745 , carp5)
  
    def listaokren(self):
        global pagina
        doc.drawString(200,740, pagaletra+" "+str(carpeta)+"    pagina"+str(pagina))
        pagina = pagina + 1               
        doc.drawString(5,725, "Num")
        doc.drawString(40,725, " Nombre del trabajador")
        doc.drawString(255,725, " Ingresos")
        isis=self.txtca_anu.get()
        sumase = 0
        if isis == "s" :
           doc.drawString(320,715, " Gratifiacion")
           sumase = 40
           
        doc.drawString(320+sumase,725, " Impto Descs")
        doc.drawString(395+sumase,725, " Otros Descs")
        doc.drawString(475+sumase,725, " pago neto")
        
        
        
        
    def listaok(self):
        global doc,y,reposn,enc,pagina
        isis=self.txtca_anu.get()
        sembu2 = int(sembu)
        #nikeo =basepro.execute("select * from movi where mo_sem >= '%s' and mo_sem<= '%s' order by mo_tra " % (sembu,str(sembux)))
        if  unica ==0 :
            nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),EMPL.EM_NOM,empl.em_pat,empl.em_mat,EMPL.em_rep  from movi inner join empl on empl.em_cla = movi.mo_tra where mo_gan>0 and mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_TRA order by em_rep,mo_tra " % (sembu,sembux))
        else :
            nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),EMPL.EM_NOM,empl.em_pat,empl.em_mat,EMPL.em_rep  from movi inner join empl on empl.em_cla = movi.mo_tra where mo_gan>0 and mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_TRA order by em_rep,mo_tra " % (sembu,sembu))
            
        salida="lista"+sembu+str(sembux)
        #ryas="LISTA"+sembu+str(sembux)+".pdf"
        doc = canvas.Canvas(ryas,pagesize=letter)
        doc.setFont("Times-Roman",10)
        reporte=0
        y=760
        paga0=0
        paga1=0
        paga2=0
        paga3=0
        paga4=0
        neto4=0
        pagai=0
        tpaga0=0
        tpaga1=0
        tpaga2=0
        tpaga3=0
        tpaga4=0
        tpagai=0
        cometra = int(self.txtca_num.get()) 
        pagina=1
        lineas = "-"*150
        mas = 0
        for row1 in nikeo.fetchall() :
          entra = False
          pos=0
          for oki in reposc:
              if int(row1[5]) == oki:
                 if reposg[pos] == tablita :
                    entra = True
              pos=pos+1
          #print int(row1[5]) , tablita
          if entra :  
  
            if reporte == 0 :
               reporte = row1[5]
               #print "cabecera " ,reporte
            termino = row1[0]
            oncedt = row1[3] + " " + row1[4] + " " + row1[2]
            gano = row1[1]

            pago = 0
            pagoc = 0
            grati = 0
            nikde =basepro.execute("select * from mode where mo_tra = '%s' and mo_sem = '%s' order by mo_tra " % (termino,sembu))            
            
            for row2 in nikde.fetchall() :
                        premio = int(row2[6])
                        if row2[3] > 9000 :
                           # row2[3]
                            pagoc = pagoc + premio

                        else :
                           if row2[3] > 8000 :
                               pago = pago + premio

                           else :
                               grati = grati +premio
                            
                          
         

            desconto=0
            
            if  y== 760:
                self.listaokemp()
                self.listaokren()
                name = reposn[int(reporte)-1]
                
                y=700
                doc.drawString( 5, y, name)
                y=y-20


            impuesto=carpimp
            #print impuesto, type(impuesto)
            netoi = ((gano + grati) * impuesto)/100
            neton = gano + grati - pagoc -pago - netoi
            opcionx = self.txtca_red.get()
            if opcionx == "5" :
                           #SALIO=STr(PAGOS,15,2)
                           salio = str(round(neton,2))
                           salio2 = salio.find(".")
                           salio3=len(salio)                     
                           
                           salia = salio[salio2-1:salio3+1]
                           
                           #SALIA=SUBSTR(SALIO,12,4)
                           salie=float(salia)
                           #SALIE=VAL(SALIA)
                           if salie > 7 :
                              neton = neton - salie + 10
                           else :
                              if salie > 3 :
                                 neton = neton - salie + 5
                              else :
                                 neton = neton - salie
                           #print salio,salio2,salia,neton      
            else :
                           if opcionx == "10" :
                              #SALIO=STr(PAGOS,15,2)
                               salio = str(round(neton,2))
                               salio2 = salio.find(".")
                               salio3=len(salio)                     
                               
                               salia = salio[salio2-1:salio3+1]
                               
                               #SALIA=SUBSTR(SALIO,12,4)
                               salie=float(salia)
                               #SALIE=VAL(SALIA)
                               
                               if salie > 7 :
                                  neton = neton - salie + 10
                               else :
                                  neton = neton - salie
                               # salio,salio2,salia,neton       
                           else :
                               if opcionx == "0" :
                                 #SALIO=STr(PAGOS,15,2)
                                   salio = str(round(neton,2))
                                   salio2 = salio.find(".")
                                   salio3=len(salio)                     
                                   
                                   salia = salio[salio2:salio3+1]
                                   
                                   #SALIA=SUBSTR(SALIO,12,4)
                                   salie=float(salia)
                                   #SALIE=VAL(SALIA)
                                   
                                   neton = neton - salie 
                                   # salio,salio2,salia,neton       


            if reporte == row1[5] :

               if renglon == 25:
                   nadanda=0
               else :    
                   doc.setFont("Times-Roman",12)
                   doc.drawString( 5, y, termino)
                   cometra=cometra+1
                   doc.drawString( 40, y, str(cometra)+" "+oncedt)
                   if isis == "s" :
                      mas=40
                   else :
                      mas=0
                      
                   doc.drawString( 275, y, str(round(gano,2)).rjust(8))
                   if mas==40:
                      doc.drawString( 325, y, str(round(grati,2)).rjust(8))
                       
                   doc.drawString( 325+mas, y, str(round(netoi,2)).rjust(8))
                   
                   doc.drawString( 355+mas, y, str(round(pago,2)).rjust(8))
                   doc.drawString( 425+mas, y, str(round(pagoc,2)).rjust(8))
                   doc.drawString( 495+mas, y, str(round(neton,2)).rjust(8))
                   if renglon==60 :
                      doc.drawString( 530+mas, y, ".................")
                      
                   y=y-renglon
               paga0 = paga0 + grati
               paga1 = paga1 + gano
               paga2 = paga2 + pago
               paga3 = paga3 + pagoc
               neto4 = neto4 + neton    
               pagai = pagai + netoi
               tpaga0 = tpaga0 + grati
               tpaga1 = tpaga1 + gano
               tpaga2 = tpaga2 + pago
               tpaga3 = tpaga3 + pagoc
               tpaga4 = tpaga4 + neton
               tpagai = tpagai + netoi
                   

            else :
               name = reposn[int(reporte)-1]
               if renglon == 25:
                   nadanda=0
               else :
                   if renglon==60 :
                       
                       y=y+20
                   
                
               doc.setFont("Times-Roman",10)
               doc.drawString( 5, y, "total del ")
               doc.drawString( 40, y, reporte + name + lineas)
               y=y-10
               
               doc.drawString( 275, y, str(round(paga1,2)).rjust(8))
               if isis == "s" :
                  doc.drawString( 325+mas, y, str(round(paga0,2)).rjust(8))
                
               doc.drawString( 325+mas, y, str(round(pagai,2)).rjust(8))
               
               doc.drawString( 355+mas, y, str(round(paga2,2)).rjust(8))
               doc.drawString( 425+mas, y, str(round(paga3,2)).rjust(8))
               doc.drawString( 495+mas, y, str(round(neto4,2)).rjust(8))
               tpaga0 = tpaga0 + grati
               tpaga1 = tpaga1 + gano
               tpaga2 = tpaga2 + pago
               tpaga3 = tpaga3 + pagoc
               tpaga4 = tpaga4 + neton
               tpagai = tpagai + netoi
               
               if renglon == 25:
                   nadanada=0
               else :    
                   y=y-renglon
                   doc.showPage()
                   self.listaokemp()
                   self.listaokren()
                   
                   y=700
               reporte = row1[5]

               name = reposn[int(reporte)-1]
               doc.drawString( 5, y, name)
               y=y-20
               if renglon == 25:
                   nadanada=0
               else :    
                   doc.setFont("Times-Roman",10)
                   doc.drawString( 5, y, termino)
                   cometra=cometra+1
                   doc.drawString( 40, y, str(cometra) + " "+oncedt)
                   doc.drawString( 275, y, str(round(gano,2)).rjust(8))
                   if mas==40:
                      doc.drawString( 275, y, str(round(grati,2)).rjust(8))

                   doc.drawString( 325+mas, y, str(round(netoi,2)).rjust(8))
                   
                   doc.drawString( 380+mas, y, str(round(pago,2)).rjust(8))
                   doc.drawString( 425+mas, y, str(round(pagoc,2)).rjust(8))
                   doc.drawString( 495+mas, y, str(round(neton,2)).rjust(8))
               paga1 = gano
               paga2 = pago
               paga3 = pagoc
               neto4 = neton
               pagai = netoi   
               y = y-renglon
                          
               
            if y < 50 :
                  doc.showPage()
                  y=760
                   
               #print oncedt
               
        if paga1>0:
               y = y - 10
               name = reposn[int(reporte)-1]
               doc.setFont("Times-Roman",10)
               doc.drawString( 5, y, "total del ")
               doc.drawString( 40, y, reporte + name +lineas)
               
               y=y-10                
               doc.drawString( 275, y, str(round(paga1,2)).rjust(8))
               if mas==40:
                  doc.drawString( 325, y, str(round(paga0,2)).rjust(8))
                   
               doc.drawString( 325+mas, y, str(round(pagai,2)).rjust(8))
               
               doc.drawString( 380+mas, y, str(round(paga2,2)).rjust(8))
               doc.drawString( 420+mas, y, str(round(paga3,2)).rjust(8))
               doc.drawString( 495+mas, y, str(round(neto4,2)).rjust(8))

        if tpaga1>0:
               
               y=y-10
               doc.drawString( 5, y, "costo global ")
               doc.drawString( 275, y, str(round(tpaga1,2)).rjust(8))
               if mas==40:
                  doc.drawString( 325, y, str(round(tpaga0,2)).rjust(8))
               
               doc.drawString( 325+mas, y, str(round(tpagai,2)).rjust(8))
               
               doc.drawString( 380+mas, y, str(round(tpaga2,2)).rjust(8))
               doc.drawString( 420+mas, y, str(round(tpaga3,2)).rjust(8))
               doc.drawString( 495+mas, y, str(round(tpaga4,2)).rjust(8))

            
        doc.save()
      

##
    def listaoke(self):
            isis=self.txtca_anu.get()
               
            global doc,y,reposn,enc,pagina
            sembu2 = int(sembu)
            #nikeo =basepro.execute("select * from movi where mo_sem >= '%s' and mo_sem<= '%s' order by mo_tra " % (sembu,str(sembux)))
            if  unica ==0 :
                nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),EMPL.EM_NOM,empl.em_pat,empl.em_mat,EMPL.em_rep  from movi inner join empl on empl.em_cla = movi.mo_tra where mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_TRA order by em_rep,mo_tra " % (sembu,sembux))
            else :
                nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),EMPL.EM_NOM,empl.em_pat,empl.em_mat,EMPL.em_rep  from movi inner join empl on empl.em_cla = movi.mo_tra where mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_TRA order by em_rep,mo_tra " % (sembu,sembu))
                
            salida="lista"+sembu+str(sembux)
            #ryas="LISTA"+sembu+str(sembux)+".pdf"
            doc = canvas.Canvas(ryas,pagesize=letter)
            doc.setFont("Times-Roman",10)
            cometra= int(self.txtca_num.get())
            reporte=0
            ncargo=0
            nvlta=0
            y=760
            paga0=0
            paga1=0
            paga2=0
            paga3=0
            paga4=0
            neto4=0
            #cometra = 0
            lineas = "-"*150
            pagina=1
            for row1 in nikeo.fetchall() :

              entra = False
              pos=0
              for oki in reposc:
                  if int(row1[5]) == oki:
                     if reposg[pos] == tablita :
                        entra = True
                  pos=pos+1
              #print int(row1[5]) , tablita
              if entra :  


                if reporte == 0 :
                   reporte = row1[5]
                   #print "cabecera " ,reporte
                termino = row1[0]
                oncedt = row1[3] + " " + row1[4] + " " + row1[2]
                gano = row1[1]

                pago = 0
                pagoc = 0
                gpago = 0
                nikde =basepro.execute("select * from mode where mo_tra = '%s' and mo_sem = '%s' order by mo_tra " % (termino,sembu))            
                
                for row2 in nikde.fetchall() :
                            premio = int(row2[6])
                            if row2[3] > 9000 :
                               # row2[3]
                               pagoc = pagoc + premio
                            else :
                               if row2[3] > 8000 :
                                  pago = pago + premio
                               else :
                                  gpago = gpago + premio

                desconto=0
                #gpago=0

                    
                if  y== 760:
                    #self.listaokemp()
                    #self.listaokren()
                    name = reposn[int(reporte)-1]
                    
                    y=760
                    #doc.drawString( 5, y, name)
                    y=y-20


                impuesto=carpimp
                netoi = ((gano + gpago) * impuesto)/100
                #print gano,impuesto,(gano*impuesto)/100
                neton = gano - pagoc -pago - netoi + gpago
                #neton = gano - pagoc -pago
                opcionx = self.txtca_red.get()
                if opcionx == "5" :
                               #SALIO=STr(PAGOS,15,2)
                               salio = str(round(neton,2))
                               salio2 = salio.find(".")
                               salio3=len(salio)                     
                               
                               salia = salio[salio2-1:salio3+1]
                               
                               #SALIA=SUBSTR(SALIO,12,4)
                               salie=float(salia)
                               #SALIE=VAL(SALIA)
                               if salie > 7 :
                                  neton = neton - salie + 10
                               else :
                                  if salie > 3 :
                                     neton = neton - salie + 5
                                  else :
                                     neton = neton - salie
                               #print salio,salio2,salia,neton      
                else :
                               if opcionx == "10" :
                                  #SALIO=STr(PAGOS,15,2)
                                   salio = str(round(neton,2))
                                   salio2 = salio.find(".")
                                   salio3=len(salio)                     
                                   
                                   salia = salio[salio2-1:salio3+1]
                                   
                                   #SALIA=SUBSTR(SALIO,12,4)
                                   salie=float(salia)
                                   #SALIE=VAL(SALIA)
                                   
                                   if salie > 7 :
                                      neton = neton - salie + 10
                                   else :
                                      neton = neton - salie
                                   # salio,salio2,salia,neton       
                               else :
                                   if opcionx == "0" :
                                     #SALIO=STr(PAGOS,15,2)
                                       salio = str(round(neton,2))
                                       salio2 = salio.find(".")
                                       salio3=len(salio)                     
                                       
                                       salia = salio[salio2:salio3+1]
                                       
                                       #SALIA=SUBSTR(SALIO,12,4)
                                       salie=float(salia)
                                       #SALIE=VAL(SALIA)
                                       
                                       neton = neton - salie 
                                       # salio,salio2,salia,neton       

                if nvlta == 0 :
                    ncargo = 10
                else :
                    ncargo = 275
                   
                if reporte == row1[5] :

                   if renglon == 25:
                       nadanda=0
                   else :    

                       doc.setFont("Times-Roman",12)
                       name = reposn[int(reporte)-1]
                       cometra = cometra + 1
                       #y=y-5
                       doc.drawString( 15+10, y, str(cometra)+"  "+name + " "+ str(sembu) + " - " + str(sembux))
                       doc.drawString( 15+275, y, str(cometra)+"  "+name + " "+ str(sembu) + " - " + str(sembux))
                       

                       y=y-20
                       doc.setFont("Times-Roman",10)
                       doc.drawString( 15+10, y, row1[0]+"    "+oncedt)
                       #doc.drawString( 35+10, y-20, " pago :"+str(round(gano,2))+"   impuesto :"+str((netoi*-1)))
                       doc.drawString( 35+10, y-20, " pago :"+str(round(gano,2))+"    :"+str((netoi*-1)))
                       
                       doc.drawString( 15+10, y-40,  " ded " + str(round(pago,2)))
                       doc.drawString( 85+10, y-40,  "-- " + str(round(pagoc,2)))
                       
                       if isis == "S" or isis=="s" :
                           doc.drawString( 95+10+35, y-40,  "-gratificacion - " )
                           doc.drawString( 95+10+65, y-60,  str(round(gpago,2)))
                                           
                       doc.drawString( 15+10, y-70,  " pago neto : ")
                       doc.drawString( 75+10, y-70, '{:,}'.format(neton)) 
                       doc.drawString( 15+10, y-85,  ".................         .................    .................   .................")



                       doc.drawString( 15+275, y, row1[0]+"    "+oncedt)
                       doc.drawString( 35+275, y-20, " pago :"+str(round(gano,2))+"    :"+str(round((netoi*-1),2)))
                       doc.drawString( 15+275, y-40,  " ded " + str(round(pago,2)))
                       doc.drawString( 85+275, y-40,  "-- " + str(round(pagoc,2)))
                       if isis == "S" or isis=="s" :
                           doc.drawString( 95+275+35, y-40,  "-gratificacion - " )
                           doc.drawString( 95+275+65, y-60,  str(round(gpago,2)))
                                           
 
                       doc.drawString( 15+275, y-70,  " pago neto : ")
                       doc.drawString( 75+275, y-70, '{:,}'.format(neton)) 
                       doc.drawString( 15+275, y-85,  ".................         .................    .................   .................")
                           
                       y=y-renglon-25
                   paga0 = paga0 + gpago
                   paga1 = paga1 + gano
                   paga2 = paga2 + pago
                   paga3 = paga3 + pagoc
                   neto4 = neto4 + neton    
                       

                else :
                   name = reposn[int(reporte)-1]
                   if renglon == 25:
                       nadanda=0
                   else :
                       if renglon==60 :
                           
                           y=y+20
                       
                    
                   doc.setFont("Times-Roman",10)
                   doc.drawString( 5, y, "total del ")
                   doc.drawString( 40, y, reporte + name + lineas)
                   y=y-10
                   doc.drawString( 275, y, str(round(paga1,2)).rjust(8))
                   doc.drawString( 275, y-20, str(round(paga0,2)).rjust(8))
                   doc.drawString( 350, y, str(round(paga2,2)).rjust(8))
                   doc.drawString( 420, y, str(round(paga3,2)).rjust(8))
                   doc.drawString( 495, y, str(round(neto4,2)).rjust(8))
                   if renglon == 25:
                       nadanada=0
                   else :    
                       y=y-renglon
                       doc.showPage()
                       #self.listaokemp()
                       #self.listaokren()
                       
                       y=760
                   reporte = row1[5]

                   name = reposn[int(reporte)-1]
                   #doc.drawString( 5, y, name)
                   y=y-20
                   if renglon == 25:
                       nadanada=0
                   else :    
                       doc.setFont("Times-Roman",10)
                       name = reposn[int(reporte)-1]
                       doc.drawString( 15, y, name + " "+ str(sembu) + " - " + str(sembux))
                       y=y-20
                       cometra=cometra+1
                       doc.drawString( 15, y, row1[0]+" "+str(cometra)+"   "+oncedt)
                       doc.drawString( 35, y-20, " pago :"+str(round(gano,2)))
                       doc.drawString( 15, y-40,  " ded " + str(round(pago,2)))
                       doc.drawString( 95, y-40,  "--" + str(round(pagoc,2)))
                       if isis == "S" or isis=="s" :
                           doc.drawString( 95+10+35, y-40,  "-gratificacion - " )
                           doc.drawString( 95+10+65, y-60,  str(round(gpago,2)))
                       #doc.drawString( 15, y-70,  " pago neto : "+str(round(neton,2)))
                       doc.drawString( 15, y-70,  " pago neto : ")
                       doc.drawString( 75, y-70, '{:,}'.format(neton))

                       doc.drawString( 15, y-90,  ".................         .................")

                       doc.drawString( 15+275, y,  row1[0]+" "+str(cometra)+"   "+oncedt)
                       doc.drawString( 35+275, y-20, " pago :"+str(round(gano,2))+"   impuesto :"+str(round((netoi*-1),2)))
                       doc.drawString( 15+275, y-40,  " ded " + str(round(pago,2)))
                       doc.drawString( 85+275, y-40,  "-- " + str(round(pagoc,2)))
                       if isis == "S" or isis=="s" :
                           doc.drawString( 95+275+35, y-40,  "-gratificacion - " )
                           doc.drawString( 95+275+65, y-60,  str(round(gpago,2)))
                                           
 
                       doc.drawString( 15+275, y-70,  " pago neto : ")
                       doc.drawString( 75+275, y-70, '{:,}'.format(neton)) 
                       doc.drawString( 15+275, y-85,  ".................         .................    .................   .................")
                       y=y-25


                   paga0 = gpago
                   paga1 = gano
                   paga2 = pago
                   paga3 = pagoc
                   paga4 = neton
                   y = y-renglon
                              
                   
                if y < 50 :
                      doc.showPage()
                      y=760
                       
                   #print oncedt
                   
            if paga1>0:
                   y = y - 10
                   name = reposn[int(reporte)-1]
                   doc.setFont("Times-Roman",10)
                   doc.drawString( 5, y, "total del ")
                   doc.drawString( 40, y, reporte + name +lineas)
                   
                   y=y-10                
                   doc.drawString( 275, y, str(round(paga1,2)).rjust(8))
                   doc.drawString( 275, y-20, str(round(paga0,2)).rjust(8))
                   doc.drawString( 350, y, str(round(paga2,2)).rjust(8))
                   doc.drawString( 420, y, str(round(paga3,2)).rjust(8))
                   doc.drawString( 495, y, str(round(neto4,2)).rjust(8))

                
            doc.save()
          


##        


    def lista1 (self):

        global doc,y,reposn,enc,pagina
        sembu2 = int(sembu)
        #nikeo =basepro.execute("select * from movi where mo_sem >= '%s' and mo_sem<= '%s' order by mo_tra " % (sembu,str(sembux)))
        if  unica ==0 :
            nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),EMPL.EM_NOM,empl.em_pat,empl.em_mat,EMPL.em_rep  from movi inner join empl on empl.em_cla = movi.mo_tra where mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_TRA order by em_rep,mo_tra " % (sembu,sembux))
        else :
            nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),EMPL.EM_NOM,empl.em_pat,empl.em_mat,EMPL.em_rep  from movi inner join empl on empl.em_cla = movi.mo_tra where mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_TRA order by em_rep,mo_tra " % (sembu,sembu))
            
        salida="lista"+sembu+str(sembux)
        #ryas="LISTA"+sembu+str(sembux)+".pdf"
        doc = canvas.Canvas(ryas,pagesize=letter)
        doc.setFont("Times-Roman",10)


        #salifi=open('%s.txt' % salida,'w')
        termino = 0
        if renglon== 25 :
           y=700
        else :   
           y=0
        gano = 0
        inicia = 0
        pagina = 0
        paga = 0
        pega = 0
        poga = 0
        piga = 0
        gatot = 0
        getot = 0
        gitot = 0
        gotot = 0
        for row1 in nikeo.fetchall() :
            encargado = row1[5]
            pagador = reposg[int(encargado)-1]
            
            restadi = int(sembu)%2
           
            if restadi== 0 :
                letra = "par"
            else :
                letra = "non"
            #print ntablita,ntablita.find(letra)
            if pagador == tablita and ntablita.find(letra)>0:
                #print row1
                gano = row1[1]
                pago = 0
                oncedt = row1[3] + " " + row1[4] + " " + row1[2]
                termino = row1[0]
                if inicia == 0 :
                   enc = row1[5]
                   
                   inicia = 1
                   
                   
                if enc == row1[5] :
                   acuerdo = 1
                   
                else :
                   name = reposn[int(enc)-1]
                   if renglon == 25 :
                      y=y-renglon
                   else :   
                      y=49
                   doc.drawString( 5, y,  ' Total : '+ name+enc)
                   doc.drawString( 275, y,  str(round(paga,2)).rjust(10))
                   doc.drawString( 350, y,  str(round(pega,2)).rjust(10))
                   doc.drawString( 420, y,  str(round(poga,2)).rjust(10))
                   doc.drawString( 495, y,  str(round(piga,2)).rjust(10))
                   
                   gatot = gatot + paga  
                   getot = getot + pega
                   gotot = gotot + poga
                   gitot = gitot + piga
                      
                      
                   if renglon == 25 :
                       acuerdo = 1
                       #y=y-renglon
                     
                   else :
                       if renglon == 80 :
                           print ('no encabeza')
                           if y==0 :
                               print ("no graba")
                           else :    
                              doc.showPage()
                              y=760
                       else :
                           if y== 0 :
                               print ("no g ")
                           else :
                               doc.showPage()
                               
                           self.encabeza()
                           self.encabeza2()
                           doc.setFont("Times-Roman",10)
                        
                       

                   enc=row1[5]
                   pagina = 0
                   paga = 0
                   pega = 0
                   poga = 0
                   piga = 0
                if y < 50:
                   if renglon == 80 :
                       # "no encabeza "
                       doc.showPage()
                       y = 760
                   else :
                       print (" ss")   
                       #self.encabeza()
                       
                       #doc.drawString( 05, 730 , 'Clave')
                       #doc.drawString( 45, 730 , '  --- Nombre del Trabajador ---')
                       #doc.drawString( 250, 730 , '---Percepciones')
                       #doc.drawString( 325, 730 , '--Deducciones')
                       #doc.drawString( 400, 730 , '---otras Ded')
                       #3doc.drawString( 475, 730 , '-Neto a pagar')
                       #doc.drawString( 525, 730 , '    firma/huella')
                       try :
                            name = reposn[int(enc)-1]
                       except :
                            name = " "
                       #pagina = pagina + 1
                      
                       doc.drawString( 5, 710 , name)
                       #y = 700
                       #if unica == 0 :
                       #    doc.drawString( 470, 740 , 'semana '+str(sembu)+' -- '+str(sembux))
                       #else :
                       #    doc.drawString( 470, 740 , 'semana '+str(sembu))
                       
                       #doc.drawString( 570, 740 , 'pag :'+str(pagina))
                       #y = 700

                   
       
                  
                pago = 0
                pagoc = 0
                
                nikde =basepro.execute("select * from mode where mo_tra = '%s' and mo_sem = '%s' order by mo_tra " % (termino,sembu))            
                
                
                if renglon == 600:
                    pago  = 0
                    pagoc = 0
                else :
                    for row2 in nikde.fetchall() :
                        premio = int(row2[6])
                        if row2[3] > 9000 :
                           # row2[3]
                           pagoc = pagoc + premio
                        else :
                        
                           pago = pago + premio
         

                
                if renglon==80 :

                        if y < 50 :
                           if y== 0 :
                                print ("no ")
                           else :    
                              doc.showPage()
                           #self.encabeza()
                           # self.encabeza2()
                           y=750
                                        
                        name = reposn[int(enc)-1]
                        doc.drawString( 15, y, name+" " + str(sembu) + " - " + str(sembu2))
                        y=y-20
                        doc.drawString( 15, y, row1[0]+" "+oncedt)
                        doc.drawString( 35, y-20, " pago :"+str(round(gano,2)))
                        doc.drawString( 15, y-40,  " ded " + str(round(pago,2)))
                        doc.drawString( 95, y-40,  "--" + str(round(pagoc,2)))
                        opcionx = self.txtca_red.get()
                        neton = gano-pago-pagoc
                        if opcionx == "5" :
                           #SALIO=STr(PAGOS,15,2)
                           salio = str(round(neton,2))
                           salio2 = salio.find(".")
                           salio3=len(salio)                     
                           
                           salia = salio[salio2-1:salio3+1]
                           
                           #SALIA=SUBSTR(SALIO,12,4)
                           salie=float(salia)
                           #SALIE=VAL(SALIA)
                           if salie > 7 :
                              neton = neton - salie + 10
                           else :
                              if salie > 3 :
                                 neton = neton - salie + 5
                              else :
                                 neton = neton - salie
                           #print salio,salio2,salia,neton      
                        else :
                           if opcionx == "10" :
                              #SALIO=STr(PAGOS,15,2)
                               salio = str(round(neton,2))
                               salio2 = salio.find(".")
                               salio3=len(salio)                     
                               
                               salia = salio[salio2-1:salio3+1]
                               
                               #SALIA=SUBSTR(SALIO,12,4)
                               salie=float(salia)
                               #SALIE=VAL(SALIA)
                               
                               if salie > 7 :
                                  neton = neton - salie + 10
                               else :
                                  neton = neton - salie
                               # salio,salio2,salia,neton       
                           else :
                               if opcionx == "0" :
                                 #SALIO=STr(PAGOS,15,2)
                                   salio = str(round(neton,2))
                                   salio2 = salio.find(".")
                                   salio3=len(salio)                     
                                   
                                   salia = salio[salio2:salio3+1]
                                   
                                   #SALIA=SUBSTR(SALIO,12,4)
                                   salie=float(salia)
                                   #SALIE=VAL(SALIA)
                                   
                                   neton = neton - salie 
                                   # salio,salio2,salia,neton       

                        
                        doc.drawString( 15, y-70,  " pago neto : "+str(round(neton,2)))
                        doc.drawString( 15, y-90,  ".................         .................")
                        paga = paga + gano
                        gatot = gatot + paga  

                        y=y-100
                else :     

                            
                        resultado=str(gano-pago-pagoc)
                        if renglon == 25 :
                           reata = 0
                        else :

                            if y < 50 :
                               #doc.showPage()
                               self.encabeza()
                               self.encabeza2()

                            doc.drawString( 5, y, termino)
                            doc.drawString( 40, y, oncedt)
                            doc.drawString( 275, y, str(round(gano,2)).rjust(8))
                            doc.drawString( 350, y, str(round(pago,2)).rjust(8))
                            doc.drawString( 420, y, str(round(pagoc,2)).rjust(8))
                            doc.drawString( 495, y, str(round(gano-pago-pagoc,2)).rjust(8))
                            if renglon==60 :
                               doc.drawString( 530, y, "............")
                            y=y-renglon   
                            
                        paga = paga + gano
                        pega = pega + pago
                        poga = poga + pagoc
                        piga = piga + (gano-pago-pagoc)

        if paga > 0 :
               name = reposn[int(enc)-1]
               if renglon == 25 :
                  y=y-50
               else :
                  y = 50
                  
               doc.drawString( 5, y,  ' Total : '+ name+enc) 
               #doc.drawString( 150, y,  ' Total : '+enc)
               doc.drawString( 275, y,  str(round(paga,2)).rjust(10))
               doc.drawString( 350, y,  str(round(pega,2)).rjust(10))
               doc.drawString( 420, y,  str(round(poga,2)).rjust(10))
               doc.drawString( 495, y,  str(round(piga,2)).rjust(10))

               gatot = gatot + paga  
               getot = getot + pega
               gotot = gotot + poga
               gitot = gitot + piga
               
               # renglon       
        if renglon == 25 :
               y =y - renglon
               doc.drawString( 5, y,  ' Total global : ') 
               #doc.drawString( 150, y,  ' Total : '+enc)
               doc.drawString( 275, y,  str(round(gatot,2)).rjust(10))
               doc.drawString( 350, y,  str(round(getot,2)).rjust(10))
               doc.drawString( 420, y,  str(round(gotot,2)).rjust(10))
               doc.drawString( 495, y,  str(round(gitot,2)).rjust(10))

        if gatot>0 :
            doc.save()

               
                       
        

    def costoabc1(self):
        global doc,y
        sembu = self.txtca_sem.get()
        sembux =self.txtca_sem2.get() 
        #ryas="LISTA"+sembu+str(sembux)+".pdf"
        ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/costos/abc"+sembu+str(sembux)+".pdf"
        doc = canvas.Canvas(ryas,pagesize=letter)
        sembu2 = int(sembu)
        nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),sum(mo_can),movi.mo_lab,movi.mo_car,labo.la_cla,labo.la_nom,labo.la_uni,labo.la_tip  from movi inner join labo on labo.la_cla = movi.mo_lab where mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_CAR,MO_lab order by mo_car,la_tip,mo_lab " % (sembu,sembux))
        iltipo = 0
        itipo = 0
        icarg = 0
        pagos = 0
        yyy = 0
        for abc in nikeo.fetchall() :
            carg = abc[4]
            tipo = abc[8]
            if yyy < 75 :
               if yyy==0 :
                  anexo=0
               else :
                  doc.showPage()
                  
               self.encabeza3()
               yyy= 700
            
            if icarg == 0 :
               icarg = carg
               yyy = yyy -25
               
               doc.drawString( 5, yyy,   'inicia area ' + str(carg)+"-"*95)
               #print 'inicia area ' + str(carg)

           
            if itipo == 0 :
               yyy = yyy-25
               doc.drawString( 15, yyy,  'inicia el tipo '+ str(tipo))
               #print 'inicia el tipo '+ str(tipo)
               itipo = tipo
               apaga = 0 
                
            field1=str(abc[8])
            field11=str(abc[4])
            field2=str(abc[5])
            field3=abc[6]
            field4=str(abc[1])

      
                
            if tipo == itipo :
                pagos = pagos + abc[1]
                yyy = yyy -20
                doc.drawString( 20, yyy,str(field2)+" "+str(field3)+" "+str(field4))
                #print field1,field11,field4,field2,field3,field4    

               
            else :
               
               if pagos == 0 :
                  nada = 1
               else :
                   tipohas=1
                   nikko =costapro.execute("select * from indica where in_sem >= '%s' and in_sem<= '%s' and in_are = '%s' and in_tip = '%s' " % (sembu,sembux,icarg,tipohas))
                   cargae = 0
                   cargaa = 0
                   for ahi in nikko.fetchall() :
                       
                       cargaa = ahi[2]
                       cargae = cargae + cargaa


                   nikko =costapro.execute("select * from presu where in_sem >= '%s' and in_sem<= '%s' and in_are = '%s' and in_tip = '%s' " % (sembu,sembux,icarg,itipo))
                   cargaex = 0
                   promx=0
                   for ahi in nikko.fetchall() :
                       cargaa = ahi[2]
                       cargaex = cargaex + cargaa
                       promx=promx + 1
                   if promx == 0 :
                       mak=1
                   else :    
                      cargaex = cargaex / promx

                   if cargae == 0 :
                      yyy = yyy - 25
                       
                      #doc.drawString( 015, yyy,   'tipo : ' + str(itipo) + " gasto " + str(pagos) + "HAS "+ str(cargae) + " $ : " + str(cargaex))  
                      doc.drawString( 15, yyy,   'tipo : ' + str(digito) + str(itipo) + " HAS "+ str(cargae) + " $ : " + str(cargaex) + " r " +str(pagos))
                      
                      #print 'totaliza el tipo' + str(itipo) + "  " + str(pagos) + "HAS "+ str(cargae) + " $ : " + str(cargaex)  
                   else :
                      yyy = yyy - 25
                      #doc.setFillColor(green)
                      if cargaex==0:
                         cargaex=pagos
                         doc.setFillColor(blue)
                         col = 200
                         digito=0
                      else :   
                          digito2 =round((pagos/cargae),3)
                          digito= digito2 /cargaex      
                          print (digito2,digito)               

                          if digito*100 > 100.02 :
                             doc.setFillColor(red)
                             col = 500
                          if digito*100 < 96.9  :
                             doc.setFillColor(orange)
                             col = 300
                          if digito*100 > 97 and digito*100<100.01  :
                             doc.setFillColor(green)
                             col = 400

                      #print digito,itipo,pagos/cargae,(pagos/cargae)/cargaex
                      #doc.drawString( 015, yyy,   'tipo : ' + str(itipo) + " gasto " + str(pagos) + "HAS "+ str(cargae) + " $ : " + str(cargaex))  
                         
                      doc.drawString( 15, yyy,   'tipo : '+ str(itipo) + " HAS "+ str(cargae) + " $ : " + str(cargaex) + " r " +str(pagos))
                      doc.drawString( col, yyy,  str(round(pagos/cargae,2)).rjust(10))
                      apaga = apaga + round(pagos/cargae,2)
                      doc.setFillColor(black)            
                      #print 'totaliza el tipo' + str(itipo) + "  " + str(pagos) + "HAS "+ str(cargae) + " $ : " + str(cargaex) + " costoxha " +str(pagos/cargae) + " dif " +str(cargaex-(pagos/cargae))
                   
                   if icarg == carg :
                      continua = 1
                     
                   else :
                      yyy = yyy -25
                      
                      if apaga==0:
                          nadax = 0
                      else:
                         doc.drawString( 5, yyy, 'Total del area ')
                         doc.drawString( col, yyy, str(round(apaga,2)).rjust(10))
                         yyy = yyy -25
                         apaga=0
                         pagos=0
                         cargae=0
                         cargaex=0

                      doc.drawString( 5, yyy,   'inicia area ' + str(carg)+"-"*95)
                      
                      icarg = carg
                      
                  #nikeo =costapro.execute("select * from presu where in_sem = '%s' and in_are = '%s' and in_tip = '%s' " % (inicia,apresu,pacl2))
                   yyy= yyy - 25
                   doc.drawString( 15, yyy,  'inicia el tipo '+ str(tipo))
                   #print 'inicia el tipo '+ str(tipo)
                   yyy= yyy - 20
                   doc.drawString( 20, yyy,str(field2)+" "+str(field3)+" "+str(field4))
                  
                   #print field1,field11,field4,field2,field3,field4    
                   pagos = abc[1]
                   itipo = tipo

        yyy = yyy - 25
        if yyy < 75 :
               doc.showPage()
               self.encabeza3()
               yyy= 700
                   
     
        if cargaex==0:
                         cargaex=pagos
                         doc.setFillColor(blue)
                         col = 200

        else :   
                          digito = float(((pagos/cargae)/cargaex))

                          if digito*100 > 100 :
                             doc.setFillColor(red)
                             col = 500
                          if digito*100 < 97  :
                             doc.setFillColor(orange)
                             col = 300
                          if digito*100 > 97 and digito*100<100.1  :
                             doc.setFillColor(green)
                             col = 400


        doc.drawString( 15, yyy,   'tipo : ' +str(itipo) + " HAS "+ str(cargae) + " $ : " + str(cargaex) + " r " +str(pagos))
        if cargae==0:
            messagebox.showinfo('NO EXISTE INICADOR DE AREA ') 
            
        else:
            yyy = yyy - 25
            doc.drawString( col, yyy,  str(round(pagos/cargae,2)).rjust(10))
        yyy = yyy - 25
        doc.setFillColor(black)
           
        doc.drawString( 5, yyy, 'Total del area ')
        doc.drawString( col, yyy, str(round(apaga,2)).rjust(10))
                      
                        
            #print abc
        #if cargae == 0 :
               
        #   doc.drawString( 015, yyy,   'tipo : ' + str(itipo) + " HAS "+ str(cargae) + " $ : " + str(cargaex) + " r " +str(pagos))
        #:
        doc.save()    
        messagebox.showinfo('Reporte enviado ',ryas) 

    def listadl(self):
        global renglon,ryas,sembu,sembux,reposc,reposn
        reposc = []
        reposn = []
        niko =basepro.execute("select * from cost order by co_cla " )
        for repo1 in niko.fetchall():
            reposc.append(repo1[0])
            reposn.append(repo1[1])
            #reposg.append(repo1[3])
            




        
        sembu = self.txtca_sem.get()
        sembux =self.txtca_sem2.get() 
        renglon=20
        ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/dlabores"+sembu+str(sembux)+".pdf"
        self.listadl1()
        messagebox.showinfo('INFORMACION ENVIADA A PDF ','/LISTASOKsb/REPORTE/')
        
        self.formato()
        
    def listadl1 (self):

        global doc,y,pagina,cola1,cola2,cola3,cola4,cola5
        sembu2 = int(sembu)
        #nikeo =basepro.execute("select * from movi where mo_sem >= '%s' and mo_sem<= '%s' order by mo_tra " % (sembu,str(sembux)))
        

        sembumenos = str(int(sembux) - 13)

        nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),labo.la_cla,movi.mo_sem from movi inner join labo on labo.la_cla = movi.mo_lab where  mo_sem >= ? and mo_sem<= ?  GROUP BY MO_sem order by mo_sem " , (sembumenos,sembux))
        cola1=[]
        cola2=[]
        
        cola3=[]
        cola4=[]
        cola5=[]
        
        for okok in nikeo.fetchall():
             cola2.append(okok[3])
             cola5.append(okok[1])

             cola1.append(0)
             cola4.append(0)
             cola3.append(0)
             


        letraf="F"
        nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),labo.la_cla,movi.mo_sem from movi inner join labo on labo.la_cla = movi.mo_lab where  labo.la_bsc like ? and mo_sem >= ? and mo_sem<= ?  GROUP BY MO_sem order by mo_sem " , (letraf,sembumenos,sembux))
        
        for okok in nikeo.fetchall():
              lugar = okok[3]
              plugar = 0
              for blugar in cola2:
                  if lugar == blugar:
                     cola1[plugar] = okok[1]
                     break
                  plugar = plugar + 1
              
              
        letraf="V"
        nikio =basepro.execute("select movi.mo_tra,sum(mo_gan),labo.la_cla,movi.mo_sem from movi inner join labo on labo.la_cla = movi.mo_lab where  labo.la_bsc like ? and mo_sem >= ? and mo_sem<= ?  GROUP BY MO_sem order by mo_sem " , (letraf,sembumenos,sembux))
        for okok in nikio.fetchall():
              lugar = okok[3]
              plugar = 0
              for blugar in cola2:
                  if lugar == blugar:
                     cola3[plugar] = okok[1]
                     break
                  plugar = plugar + 1
              
        letraf="A"
        nikio =basepro.execute("select movi.mo_tra,sum(mo_gan),labo.la_cla,movi.mo_sem from movi inner join labo on labo.la_cla = movi.mo_lab where  labo.la_bsc like ? and mo_sem >= ? and mo_sem<= ?  GROUP BY MO_sem order by mo_sem " , (letraf,sembumenos,sembux))
        for okok in nikio.fetchall():
              lugar = okok[3]
              plugar = 0
              for blugar in cola2:
                  if lugar == blugar:
                     cola4[plugar] = okok[1]
                     break           
                  plugar = plugar + 1
            
               

        self.mi_grafica()
        self.mi_graficasola()

        doc = canvas.Canvas(ryas,pagesize=letter)
        salida="/LISTASOKsb/"+str(carpeta)+"/REPORTE/costos/conta"+sembu+str(sembux)
        salifi=open('%s.csv' % salida,'w')
        nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),sum(mo_can),movi.mo_lab,movi.mo_car,labo.la_cla,labo.la_nom,labo.la_uni,labo.la_con,labo.la_tip  from movi inner join labo on labo.la_cla = movi.mo_lab where mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_CAR,MO_lab order by mo_car,labo.la_tip,mo_lab " % (sembu,sembux))

        termino = 0
        y=760
        gano = 0
        inicia = 0
        pagina = 0
        paga = 0
        pega = 0
        piga = 0
        puga = 0
        for row1 in nikeo.fetchall() :
            # row1
            gano = row1[1]
            pago = row1[2]
            labox=row1[5]
            
            avc=len(str(labox))
            cadena = " "*(6-avc)
            laboy=str(labox)+cadena
            oncedt = laboy + row1[6]+" " + row1[7] + " "
            
            docedt = row1[8]
            termino = row1[0]
            if inicia == 0 :
               enc = row1[4]
               laboti=row1[9]
               inicia = 1

            if  y== 760:
                self.listaokemp()
                self.dlaboremp()
                name = str(enc)
                
                y=700
                doc.drawString( 5, y, name)
                y=y-20




               
            if enc == row1[4] :
                 if laboti == row1[9] :
                    resultado=str(gano-pago)
                    avc=len(oncedt)
                    cadena = " "*(50-avc)
                    #name = reposn[int(enc)-1]
                    noncedt = str(enc) + " "+ oncedt + cadena  
                    zdocedt = len(docedt)
                    zcadena = " "*(15-zdocedt)
                    wdocedt = docedt+zcadena
                    salifi.write(wdocedt+','+str(enc)+','+oncedt+','+str(round(pago,2)).rjust(10)+','+str(round(gano,2)).rjust(10))
                    #salifi.write(regla1+","+regla2)
                    salifi.write("\n")                 
                    doc.drawString( 45, y, oncedt)
                    doc.drawString( 320, y, str(round(pago,2)).rjust(12))
                    doc.drawString( 460, y, str(round(gano,2)).rjust(12))
                    #doc.drawString( 480, y, str(round(gano-pago,2)).rjust(8))
                    y=y-renglon   
                    #piga = piga + (gano-pago)
                   
                 else :
                    doc.drawString( 320, y,  str(laboti)  + ' ____________ ')
                     
                    doc.drawString( 320, y,  str(laboti)  + ' Total tipo: ')
                    doc.drawString( 460, y,  '{:,}'.format(puga))
                    puga=0
                    puga=0

                    resultado=str(gano-pago)
                    avc=len(oncedt)
                    cadena = " "*(50-avc)
                    #name = reposn[int(enc)-1]
                    noncedt = str(enc) + " "+ oncedt + cadena  
                    zdocedt = len(docedt)
                    zcadena = " "*(15-zdocedt)
                    wdocedt = docedt+zcadena
                    laboti = row1[9]
                    salifi.write(wdocedt+','+str(enc)+','+oncedt+','+str(round(pago,2)).rjust(10)+','+str(round(gano,2)).rjust(10))
                    #salifi.write(regla1+","+regla2)
                    salifi.write("\n")
                    y = y - 30
                    
                    doc.drawString( 45, y, oncedt)
                    doc.drawString( 320, y, str(round(pago,2)).rjust(12))
                    doc.drawString( 460, y, str(round(gano,2)).rjust(12))
                    #doc.drawString( 480, y, str(round(gano-pago,2)).rjust(8))
                    y=y-renglon   
                    #piga = piga + (gano-pago)
                    



                
                 paga = paga + gano
                 pega = pega + pago
                 puga = puga + gano
 



                     
               #print row1[4]
            else :
               doc.drawString( 320, y,  str(laboti)  + ' ___________ ')
               doc.drawString( 320, y,  str(laboti)  + ' Total tipo: ')
               doc.drawString( 460, y,  '{:,}'.format(puga))
               puga=0
               y=y-30
               
               name = reposn[int(enc)-1] 
               doc.drawString( 20, y,  name + ' Total : ')
               #doc.drawString( 280, y,  str(round(pega,2)).rjust(10))
               doc.drawString( 460, y,  '{:,}'.format(paga))
           
               #doc.drawString( 480, y,  str(round(piga,2)).rjust(10))

               doc.showPage()
               self.listaokemp()
               self.dlaboremp()
               y=700
               enc=row1[4]
               laboti = row1[9]
               doc.drawString( 5, y, str(enc))
               y=y-20
               paga = 0
               pega = 0
               piga = 0
                     
               if renglon==20:
                    resultado=str(gano-pago)
                    avc=len(oncedt)
                    cadena = " "*(50-avc)
                    #name = reposn[int(enc)-1]
                    noncedt = str(enc) + " "+ oncedt + cadena  
                    zdocedt = len(docedt)
                    zcadena = " "*(15-zdocedt)
                    wdocedt = docedt+zcadena
                    salifi.write(wdocedt+','+str(enc)+','+oncedt+','+str(round(pago,2)).rjust(10)+','+str(round(gano,2)).rjust(10))
                    #salifi.write(regla1+","+regla2)
                    salifi.write("\n")                 
                    doc.drawString( 45, y, oncedt)
                    doc.drawString( 320, y, str(round(pago,2)).rjust(12))
                    doc.drawString( 460, y, str(round(gano,2)).rjust(12))
                    #doc.drawString( 480, y, str(round(gano-pago,2)).rjust(8))
                    y=y-renglon   
                    paga = paga + gano
                    pega = pega + pago
                    puga = puga + gano
          
                    #piga = piga + (gano-pago)
               
            if y < 50 :
                  doc.showPage()
                  self.listaokemp()
                  self.dlaboremp()
                  y=700
  


           


        if paga > 0 :
           name = reposn[int(enc)-1] 

           doc.drawString( 320, y,  str(laboti)  + ' Total tipo: ')
           # '{:12.2f}'.format(saldo))
           doc.drawString( 460, y,  '{:,}'.format(puga))

           #self.lbltdeb.configure(text='{:,}'.format(todebe))
           #self.lblthab.configure(text='{:,}'.format(tohabe))

           y=y-30   
 
           doc.drawString( 20, y,  name + ' Total : ')
           doc.drawString( 460, y,  '{:,}'.format(paga))
           y=y-180
           doc.drawImage("importes.png", 10, y, width=300,height=150)
           doc.drawImage("gimportes.png", 350, y, width=280,height=150)

           #doc.drawString( 280, y,  str(round(pega,2)).rjust(10))
           #doc.drawString( 460, y,  str(round(paga,2)).rjust(12))
           #doc.drawString( 480, y,  str(round(piga,2)).rjust(10))
        salifi.close   
        doc.save()        
        nikel =basepro.execute("select * from empl  " )
        nombres=[]
        nombren=[]
        for hstag in nikel.fetchall():
            nombres.append(hstag[0])
            nombren.append(hstag[1]+" "+hstag[2])
            
                           
        nikeo =basepro.execute("select movi.mo_tra, movi.mo_gan, movi.mo_can, movi.mo_lab, movi.mo_car, labo.la_cla, labo.la_nom, labo.la_uni, labo.la_con, movi.acceso,movi.mo_fec,movi.mo_pun,movi.mo_sem  from movi inner join labo on labo.la_cla = movi.mo_lab where mo_sem >= '%s' and mo_sem<= '%s'   " % (sembu,sembux))
        salida="/LISTASOKsb/"+str(carpeta)+"/REPORTE/exptxt/camo"+sembu+str(sembux)
        salifi=open('%s.csv' % salida,'w')
        #salifi.write("empleado"+","+"pagado"+","+"punitario"+","+"cantidad"+","+"cargo"+","+"dia"+","+"labor"+","+"nombre labor "+","+"U_pago")
        salifi.write("LABOR"+","+"NOMBRE LABOR"+","+"EMPLEADO"+","+"NOMBRE"+","+"cantidad"+","+"unitario"+","+"pagado"+","+"cargo"+","+"semana"+","+"dia"+","+"u_pago")

        salifi.write("\n")               
        
        for row1 in nikeo.fetchall() :
            bul=row1[0]
            lugar=nombres.index(bul)
            nombrek=nombren[lugar]
            salifi.write(str(row1[3])+","+row1[6]+","+row1[0]+","+nombrek+","+str(row1[2])+","+str(row1[11])+","+str(row1[1])+","+str(row1[4])+","+str(row1[12])+","+ str(row1[10])+","+row1[7])
            salifi.write("\n")  
        


        nikeo =basepro.execute("select mode.mo_tra,mode.mo_gan,mode.mo_can,mode.mo_lab,mode.mo_car,labo.la_cla,labo.la_nom,labo.la_uni,labo.la_con,mode.acceso,mode.mo_fec  from mode inner join labo on labo.la_cla = mode.mo_lab where mo_sem >= '%s' and mo_sem<= '%s'   " % (sembu,sembux))
        #salida="conta"+sembu+str(sembux)
        salida="/LISTASOKSB/"+str(carpeta)+"/REPORTE/exptxt/desc"+sembu+str(sembux)
        salifi=open('%s.csv' % salida,'w')
        #ryas="LISTA"+sembu+str(sembux)+".pdf"
        for row1 in nikeo.fetchall() :
            salifi.write(row1[0]+","+str(row1[1])+","+str(row1[10])+", "+str(row1[3])+","+row1[6]+","+str(row1[4])+","+str(row1[9]))
            salifi.write("\n")  
        salifi.close

        
        nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),EMPL.EM_NOM,empl.em_pat,empl.em_mat,EMPL.em_rep,EM_ING  from movi inner join empl on empl.em_cla = movi.mo_tra where mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_TRA order by em_rep,mo_tra " % (sembu,sembux))
        #nikeo =basepro.execute("select movi.mo_tra,mo_gan,EMPL.EM_NOM,empl.em_pat,empl.em_mat,EMPL.em_rep  from movi inner join empl on empl.em_cla = movi.mo_tra where mo_sem >= '%s' and mo_sem<= '%s' order by em_rep,mo_tra " % (sembu,sembux))
        
        salida="/LISTASOKSB/"+str(carpeta)+"/REPORTE/exptxt/capt"+sembu+str(sembux)
        salifi=open('%s.csv' % salida,'w')
        #for row1 in nikeo.fetchall() :
            #salifi.write(row1[0]+","+row1[3]+","+row1[4]+","+str(row1[1])+","+row1[5]+","+row1[6])
        #    salifi.write("\n")  
        salifi.close       
 
        
    def mi_grafica(self):
        global cola1
        
        y = cola1
        yy = cola3
        yyy = cola4

        
        plt.figure()
        indice=np.arange(14)
        plt.xticks(indice,cola2)
        plt.plot(y,label="FIJO",marker="+")
        plt.plot(yy,label="VARIABLE",marker="+")
        plt.plot(yyy,label="Admvo",marker="+")

        #plt.plot(yyy,label="bisAbuela",marker="+")

        plt.legend()
        plt.xlabel('semanas')
        plt.ylabel(' $ ')
        titulos='Importes pagados lista de raya ' 
        plt.grid()
        plt.title(titulos)
        plt.draw()
        plt.savefig("importes")
        

    def mi_graficasola(self):
        global cola1
        
        y = cola5
        
        plt.figure()
        indice=np.arange(14)
        plt.xticks(indice,cola2)
        plt.plot(y,label="GLOBAL",marker="+")
  
        #plt.plot(yyy,label="bisAbuela",marker="+")

        plt.legend()
        plt.xlabel('semanas')
        plt.ylabel(' $ ')
        titulos='Importes pagados lista de raya ' 
        plt.title(titulos)
        plt.grid()
        plt.draw()
        plt.savefig("Gimportes")
        
            


    def dlaboremp(self):
               global pagina
               doc.drawString( 5, 730 , 'Clave')
               doc.drawString( 45, 730 , ' Nombre de la labor ')
               doc.drawString( 320, 730 , 'unidades')
               doc.drawString( 460, 730 , 'percepciones')
               

               pagina = pagina + 1
               doc.drawString( 550, 720 , 'pag :'+str(pagina))
               #y = 700


    def lista11(self): 
 
        sembu2 = int(sembu)
        #nikeo =basepro.execute("select * from movi where mo_sem >= '%s' and mo_sem<= '%s' order by mo_tra " % (sembu,str(sembux)))
        nikeo =basepro.execute("select * from movi inner join empl on empl.em_cla = movi.mo_tra where mo_sem >= '%s' and mo_sem<= '%s' order by mo_tra " % (sembu,str(sembux)))
        salida="lista"+sembu+str(sembux)
        #ryas="LISTA"+sembu+str(sembux)+".pdf"
        doc = canvas.Canvas(ryas,pagesize=letter)
     
        #salifi=open('%s.txt' % salida,'w')
        termino = 0
        y=750
        gano = 0
        for row1 in nikeo.fetchall() :
            
            if termino == 0 :
               #print "aqui empieza"
               termino = row1[1]
               oncedt = row1[11] + " " + row1[12] + " " + row1[13]
               #print termino,oncedt
               
     
            if termino == row1[1] :
                          
                premio = row1[6]
                gano = gano + premio
                
               
            else :
                
                nikde =basepro.execute("select * from mode where mo_tra = '%s' and mo_sem = '%s'  " % (termino,sembu))
               
                pago = 0
                for row2 in nikde.fetchall() :
                   
                   premio = row2[6]
                   pago = pago + premio
   
                #print pago,termino,sembu


                if renglon==80 :
                    #oncedt = row1[11] + " " + row1[12] + " " + row1[13]
                    doc.drawString( 5, y, termino+" "+oncedt)
                    doc.drawString( 5, y-50, str(round(gano,2)))
                    doc.drawString( 5, y-100, str(round(pago,2)))
                    doc.drawString( 5, y-150, "pago neto : "+str(round(gano-pago,2)))
                    y=y-200
                    pago=0
                else :     
                        
                    resultado=str(gano-pago)
                    doc.drawString( 5, y, termino + " " + str(sembu)+ " - " +str(sembu2))
                    doc.drawString( 45, y, oncedt)
                    doc.drawString( 250, y, str(round(gano,2)))
                    doc.drawString( 300, y, str(round(pago,2)))
                    doc.drawString( 350, y, str(round(gano-pago,2)))
                    pago=0
                    if renglon==60 :
                       doc.drawString( 400, y, "...........................")
                    y=y-renglon

                termino=0
                premio = row1[6]
                
                gano = gano + premio
   
        doc.save()        
    
        
        
    def prepara(self):
        global pagosm,pagosx,vuelta,puni,puntos,fecha,truco,saldook
        truco="LIST"
        formato = "%d/%m/%y"
        puntos=[0,0,0,0,0,0,0,0]
        vuelta = 0
        tx=0
        puni = 0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.grid(column = 3,row = 7 )
       
        pagosm = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
          
        root2.focus_set()
        root2.grab_set()
        
        
        root2.geometry("500x300+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        self.txtca_sem = Entry(root2,width=2,font=("Arial ",12))
        self.txtca_sem.bind("<Return>",self.buscasem)

        self.txtca_red = Entry(root2,width=2,font=("Arial ",12))
        self.txtca_num = Entry(root2,width=3,font=("Arial ",12))
        self.txtca_anu = Entry(root2,width=1,font=("Arial ",12))

        lbl1 = Label(root2,text=" Semana ",font=("Arial ",16))
        lbl1.grid(column=1, row= 1)
        self.txtca_sem.grid(column=2,row=1)
        lbl11 = Label(root2,text="Redondeo(0,5,10) ",font=("Arial ",16))
        lbl11.grid(column=1, row= 2)
        xlbl11 = Label(root2,text="Numeral 0...",font=("Arial ",16))
        xlbl11.grid(column=1, row= 3)
        xlbl12 = Label(root2,text="Graf/Anual/ (S/N)",font=("Arial ",16))
        xlbl12.grid(column=1, row= 4)

        
        self.txtca_sem.grid(column=2,row=1)
        self.txtca_red.grid(column=2,row=2)
        self.txtca_num.grid(column=2,row=3)
        self.txtca_anu.grid(column=2,row=4)
        
        pbutton = Button(root2,text="Prepara",fg="black",command=self.lista)
        pbutton.grid(column = 1,row = 5 )
  
        
        root2.deiconify()
        root2.title("EMISION DE LISTA DE RAYA "+carp3)
        root2.wait_window(root2)

    def ailabores(self):
        # crear la rutina solo archivos con S3
        paterno="S"
        sema=int(self.txtca_sem.get())
        cargo=self.txtca_car.get()
        
        avancpro.execute("delete from avanceta ")
        kia1=basepro.execute("select * from labo where la_bsc like ? order by la_cla", ('%'+paterno+'%',)) 
        for ayuda in kia1.fetchall():
           cargox=ayuda[0]
           lanom=ayuda[1]
           prd=ayuda[5]
           vaca = "S"
           toro = prd.find(vaca)
           nume = prd[toro+1:toro+2]
           num2 = prd[toro+2:toro+3]
           
           if num2=="S" :
              numi = 1
           else :
              numi = 0
              
           if int(nume)==0 :
              nada=0
           else :
                avancpro.execute('insert into AVANCETA (AV_LAB,AV_nom,AV_VUE,AV_PRO) values (?,?,?,?)',
                                [cargox,lanom,nume,numi])

                  
        avancpro.commit()
        #print ("imprimimos")
        #cargo= raw_input("Digite el Area :")
        cargmo=int(cargo)
        hasta = avancpro.execute ("SELECT  * FROM AVANCES where AV_sem <=? and AV_ARE =? order by AV_LAB,av_sem ",(sema,cargo)) 
        ryas="/LISTASOKSB/"+str(carpeta)+"/REPORTE/costos/avan"+str(sema)+str(cargo)+".pdf"
        doc = canvas.Canvas(ryas,pagesize=letter)
  
        #ryas="avance"+str(sema)+cargo+".pdf"
        #doc = canvas.Canvas(ryas,pagesize=letter)
        comienza=0
        x=50
        y=750
        #*haste = baseTRES.execute ("select * from cables order by ca_cab "
        haste =  avancpro.execute ("select * from cables where ca_are = '%s' order by ca_cab " %(cargo))
     
        cacla=[]
        cahas=[]
        tavan=[]
        conteo = 0
        for caxbles in haste.fetchall():
                                  
            clave=caxbles[2]
            has=caxbles[3]                      
            cacla.append(clave)
            cahas.append(has)
            tavan.append(0)
            conteo = conteo + 1                      

        labory = 0
        semanay = 0
        tsema = 0
        for registro in hasta.fetchall():
            if x > 45:
                     if x != 50:
      
                        doc.showPage()
                        y=750
                        x=1
       
                     #cabecera
                     if semanay == 0 :
                        semanay = registro[0]
                                           
                     if labory == 0 :
                         labory = registro[2]
                         
                     doc.drawString( 5, y," labor - semana - ciclos ")
                     #doc.drawString( 80, y, " labor  ")
                     doc.drawString( 200, y, " C  A  B  L  E  S  ")
                     y = y-15
                     doc.drawString( 5, y,"area :"+ (cargo))
                     colx = 200
                     for nash in range(0,conteo) :
                         
                         doc.drawString( colx, y, str(cacla[nash]))
                         doc.drawString( colx, y-15, str(round(cahas[nash],3)))
       
                         colx = colx +40
                         
                          # doc.drawString( 200, y,"         Admon")
                          #doc.drawString( 300, y,"          Labor")
                     doc.drawString( colx, y, "  Total")
                     doc.line(5,y,colx,y)      
                     y = y - 30
                     doc.line(5,y,colx,y)
                     x=2
            if semanay == registro[0] and labory == registro[2]  :
               for nash in range(0,conteo) :
                   if registro[3] == cacla[nash]:
                      dame1=tavan[nash]
                      tavan[nash] = dame1 + registro[4]
                      # doss = str(registro[0])
                      #doc.drawString( 40,y,doss)
                      #3tres = str(registro[2])        
                      #doc.drawString( 80, y,tres)
                      #cuat = str(registro[3])
                      #doc.drawString( 165, y,cuat)
                      #cinc = str(registro[4])
                      #doc.drawString( 190, y,cinc)
                      #y=y-15
                      #x=x+1

                      break

                    
                  
               tsema = tsema + registro[4]
            else :
               hasti = avancpro.execute ("select * from avanceta ")
               nombrela = ""
               valores = 0
               periodo=0
               for casmo in hasti.fetchall():
                   
                   if casmo[2] == labory:
                      valores = round(casmo[4] ,0)
                      periodo = casmo[5]
                      nombrela =casmo[3]
                      if periodo == 0 :
                         rvlta = " Semanas"
                      else   :
                         rvlta =" x sem"
                      doc.drawString( 5,y,nombrela+" "+str(semanay)+" "+str(valores)+rvlta)
                      break

               
       
               
               
               colx = 200
               for nash in range(0,conteo) :
                      carga1 =  round(tavan[nash],2) - round((cahas[nash] * valores),2)
                      print (carga1,round(tavan[nash],2), round((cahas[nash] * valores),2))
                      if periodo == 0 :
                         if tavan[nash]==0 :
                            doc.drawString( colx,y,"") 
                            # no imprime
                            
                         else :   
                             doc.drawString( colx, y, str(round(tavan[nash],2)))
                             
                      else :
                          if carga1 == 0 :
                             # no imprime
                             doc.setFillColor(green)
                             doc.drawString( colx,y,"###")
                          else :
                             if carga1 > 0 :
                                doc.setFillColor(blue)
                             else :   
                                doc.setFillColor(red)     

                             doc.drawString( colx, y, str(carga1))
                             doc.setFillColor(black)
                      #doc.drawString( colx, y, str(tavan[nash]))
                          
                      colx = colx +40
                      tavan[nash] = 0
     
               doc.drawString( colx, y,str(tsema))
               
               for nash in range(0,conteo) :
                       if registro[3] == cacla[nash]:
                          dame1=tavan[nash]
                          tavan[nash] = registro[4]
                          break


               tsema = registro[4]
               if labory  != registro[2] :
                  doc.line(5,y,colx,y)
                  y = y -15
                  x = x + 1
                  colx = 200
                  for nash in range(0,conteo) :
                         
                         doc.drawString( colx, y, str(cacla[nash]))
                         doc.drawString( colx, y-15, str(round(cahas[nash],3)))
       
                         colx = colx +40
                  y = y -15
                  doc.line(5,y,colx,y)


                  

      
               semanay = registro[0]
               labory = registro[2]
               #doc.line(05,y,colx,y)
      
               y = y -15
               x = x + 1
      


        colx = 200


        hasti = avancpro.execute ("select * from avanceta ")
        nombrela = ""
        valores = 0
        for casmo in hasti.fetchall():
                   
           if casmo[2] == labory:
              valores = round(casmo[4] ,3)
              periodo = casmo[5]
              nombrela =casmo[3]
              if periodo == 0 :
                         rvlta = " Semanas"
              else   :
                         rvlta =" x sem"

              doc.drawString( 5,y,nombrela+" "+str(semanay)+" "+str(valores)+rvlta)
              break


              doc.drawString( 5,y,nombrela+" "+str(semanay)+" "+str(valores))
              break
        colx = 200
               
        for nash in range(0,conteo) :
             carga1 =  round(tavan[nash],2) - round((cahas[nash] * valores),2)
             if periodo == 0 :
                      if tavan[nash]==0 :
                          doc.drawString(colx,y,"")
                      else :    
                          doc.drawString( colx, y, str(round(tavan[nash],2)))
             else :
                      if carga1 == 0 :
                        doc.setFillColor(green)
                        doc.drawString(colx,y,"###")
                      else :

                        if carga1 > 0 :
                                doc.setFillColor(blue)
                        else :   
                                doc.setFillColor(red)     

                        doc.drawString( colx, y, str(carga1))
                        doc.setFillColor(black)
                      #doc.drawString( colx, y, str(tavan[nash]))
             colx = colx +40
             tavan[nash] = 0
        doc.drawString( colx, y,str(tsema))
        doc.save()


    def alabores(self):
        global pagosm,pagosx,vuelta,puni,puntos,fecha,truco,saldook
        truco="LIST"
        formato = "%d/%m/%y"
        puntos=[0,0,0,0,0,0,0,0]
        vuelta = 0
        tx=0
        puni = 0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.grid(column = 3,row = 7 )
       
        pagosm = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
          
        root2.focus_set()
        root2.grab_set()
        
        truco = "RESEAVA"
        
        root2.geometry("500x300+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        self.txtca_sem = Entry(root2,width=2,font=("Arial ",12))
        self.txtca_lab =  Entry(root2,width=4,font=("Arial ",12))
        self.txtca_car =  Entry(root2,width=4,font=("Arial ",12))
        

        self.txtca_lab.bind("<Return>",self.buscal)
        self.txtca_car.bind("<Return>",self.buscaa)

        lbl1 = Label(root2,text=" Semana Actual:",font=("Arial ",16))
        lbl1.grid(column=1, row= 1)
        self.txtca_sem.grid(column=2,row=1)


        lbl3 = Label(root2,text=" Labor :",font=("Arial ",16))
        lbl3.grid(column=1, row= 3)
        self.txtca_lab.grid(column=2,row=3)
        #self.lbllab.configure(text=okletra,font=("Arial ",12))
        self.lbllab = Label(root2,text=" Labor :",font=("Arial ",16))
        self.lbllab.grid(column=3,row=3)
        #self.lbluni.configure(text=vuelta,font=("Arial ",12))
        self.lbluni = Label(root2,text=" unidad :",font=("Arial ",16))
        self.lbluni.grid(column=4,row=3)
        lbl4 = Label(root2,text=" CARGO A :",font=("Arial ",16))
        lbl4.grid(column=1, row= 4)
        self.txtca_car.grid(column=2,row=4)
           
        self.lblcar = Label(root2,text=" CARGO A :",font=("Arial ",16))
        self.lblcar.grid(column=3, row= 4)
        
              
        pbutton = Button(root2,text="Reporte",fg="black",command=self.ailabores)
        pbutton.grid(column = 1,row = 6 )

        pbutton = Button(root2,text="Consulta",fg="black",command=self.actualiza)
        pbutton.grid(column = 2,row = 6 )


        self.lista2 = Listbox(root2,height=6,width=45)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista2.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista2.configure(yscrollcommand=self.scrollbar.set,state='normal')
        #self.lista2.bind('<Double-1>', self.onselect)
        self.lista2.grid(column=3,row=8)

       
        root2.deiconify()
        root2.title("REPORTE DE AVANCES "+carp3)
        root2.wait_window(root2)


        
    def dlabores(self):
        global pagosm,pagosx,vuelta,puni,puntos,fecha,truco,saldook
        truco="LIST"
        formato = "%d/%m/%y"
        puntos=[0,0,0,0,0,0,0,0]
        vuelta = 0
        tx=0
        puni = 0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.grid(column = 3,row = 7 )
       
        pagosm = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
          
        root2.focus_set()
        root2.grab_set()
        
        truco = "RESERVA"
        
        root2.geometry("500x300+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        self.txtca_sem = Entry(root2,width=2,font=("Arial ",12))
        self.txtca_sem2 = Entry(root2,width=2,font=("Arial ",12))
        self.txtca_lab =  Entry(root2,width=4,font=("Arial ",12))
        self.txtca_car =  Entry(root2,width=4,font=("Arial ",12))
        

        self.txtca_lab.bind("<Return>",self.buscal)
        self.txtca_car.bind("<Return>",self.buscaa)

        lbl1 = Label(root2,text=" Semana Ini:",font=("Arial ",16))
        lbl1.grid(column=1, row= 1)
        self.txtca_sem.grid(column=2,row=1)

        lbl2 = Label(root2,text=" Semana Fin :",font=("Arial ",16))
        lbl2.grid(column=1, row= 2)
        self.txtca_sem2.grid(column=2,row=2)

        lbl3 = Label(root2,text=" Labor :",font=("Arial ",16))
        lbl3.grid(column=1, row= 3)
        self.txtca_lab.grid(column=2,row=3)
        #self.lbllab.configure(text=okletra,font=("Arial ",12))
        self.lbllab = Label(root2,text=" Labor :",font=("Arial ",16))
        self.lbllab.grid(column=3,row=3)
        #self.lbluni.configure(text=vuelta,font=("Arial ",12))
        self.lbluni = Label(root2,text=" unidad :",font=("Arial ",16))
        self.lbluni.grid(column=4,row=3)
        lbl4 = Label(root2,text=" CARGO A :",font=("Arial ",16))
        lbl4.grid(column=1, row= 4)
        self.txtca_car.grid(column=2,row=4)
           
        self.lblcar = Label(root2,text=" CARGO A :",font=("Arial ",16))
        self.lblcar.grid(column=3, row= 4)
        
              
        pbutton = Button(root2,text="Prepara Poliza",fg="black",command=self.listadl)
        pbutton.grid(column = 1,row = 6 )

        pbutton = Button(root2,text="Consulta",fg="black",command=self.actualiza)
        pbutton.grid(column = 2,row = 6 )



        self.lista2 = Listbox(root2,height=6,width=45)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista2.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista2.configure(yscrollcommand=self.scrollbar.set,state='normal')
        #self.lista2.bind('<Double-1>', self.onselect)
        self.lista2.grid(column=3,row=8)



        
        root2.deiconify()
        root2.title("EMISION DE COSTOS "+carp3)
        root2.wait_window(root2)

    def costoabc(self):
        global pagosm,pagosx,vuelta,puni,puntos,fecha,truco,saldook
        truco="LIST"
        formato = "%d/%m/%y"
        puntos=[0,0,0,0,0,0,0,0]
        vuelta = 0
        tx=0
        puni = 0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.grid(column = 3,row = 7 )
       
        pagosm = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
          
        root2.focus_set()
        root2.grab_set()
        
        truco = "RESERVA"
        
        root2.geometry("500x300+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        self.txtca_sem = Entry(root2,width=2,font=("Arial ",12))
        self.txtca_sem2 = Entry(root2,width=2,font=("Arial ",12))
        self.txtca_lab =  Entry(root2,width=4,font=("Arial ",12))
        self.txtca_car =  Entry(root2,width=4,font=("Arial ",12))
        

        self.txtca_lab.bind("<Return>",self.buscal)
        self.txtca_car.bind("<Return>",self.buscaa)

        lbl1 = Label(root2,text=" Semana Ini:",font=("Arial ",16))
        lbl1.grid(column=1, row= 1)
        self.txtca_sem.grid(column=2,row=1)

        lbl2 = Label(root2,text=" Semana Fin :",font=("Arial ",16))
        lbl2.grid(column=1, row= 2)
        self.txtca_sem2.grid(column=2,row=2)

        lbl3 = Label(root2,text=" Labor :",font=("Arial ",16))
        lbl3.grid(column=1, row= 3)
        self.txtca_lab.grid(column=2,row=3)
        #self.lbllab.configure(text=okletra,font=("Arial ",12))
        self.lbllab = Label(root2,text=" Labor :",font=("Arial ",16))
        self.lbllab.grid(column=3,row=3)
        #self.lbluni.configure(text=vuelta,font=("Arial ",12))
        self.lbluni = Label(root2,text=" unidad :",font=("Arial ",16))
        self.lbluni.grid(column=4,row=3)
        lbl4 = Label(root2,text=" CARGO A :",font=("Arial ",16))
        lbl4.grid(column=1, row= 4)
        self.txtca_car.grid(column=2,row=4)
           
        self.lblcar = Label(root2,text=" CARGO A :",font=("Arial ",16))
        self.lblcar.grid(column=3, row= 4)
        
              
        pbutton = Button(root2,text="Prepara Poliza",fg="black",command=self.costoabc1)
        pbutton.grid(column = 1,row = 6 )

        pbutton = Button(root2,text="Consulta",fg="black",command=self.actualiza)
        pbutton.grid(column = 2,row = 6 )



        self.lista2 = Listbox(root2,height=6,width=45)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista2.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista2.configure(yscrollcommand=self.scrollbar.set,state='normal')
        #self.lista2.bind('<Double-1>', self.onselect)
        self.lista2.grid(column=3,row=8)



        
        root2.deiconify()
        root2.title("ANALISIS  DE COSTOS ABC")
        root2.wait_window(root2)



    def auditar(self):
        labo=self.txtca_sem.get()
        area=self.txtca_sem.get()        
        nikeo =basepro.execute("select * from movi inner join empl on empl.em_cla = movi.mo_tra where mo_lab = '%s' and mo_car= '%s' order by mo_sem  " % (labo,area))
        

        
    def audita(self):
        global pagosm,pagosx,vuelta,puni,puntos,fecha,truco,saldook
        truco="LIST"
        formato = "%d/%m/%y"
        puntos=[0,0,0,0,0,0,0,0]
        vuelta = 0
        tx=0
        puni = 0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.grid(column = 3,row = 7 )
       
        pagosm = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
          
        root2.focus_set()
        root2.grab_set()
        
        
        root2.geometry("500x300+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        self.txtca_sem = Entry(root2,width=4,font=("Arial ",12))
        self.txtca_sem2 = Entry(root2,width=4,font=("Arial ",12))

     
        lbl1 = Label(root2,text=" Labores :",font=("Arial ",16))
        lbl1.grid(column=1, row= 1)
        self.txtca_sem.grid(column=2,row=1)

        lbl2 = Label(root2,text=" Area  :",font=("Arial ",16))
        lbl2.grid(column=1, row= 2)
        self.txtca_sem2.grid(column=2,row=2)

        
        pbutton = Button(root2,text="Busca ",fg="black",command=self.auditar)
        pbutton.grid(column = 1,row = 4 )

        
        root2.deiconify()
        root2.title("AUDITORIAS ")
        root2.wait_window(root2)



        
    def businf(self):

        global pagosm,pagosx,vuelta,puni,puntos,fecha,truco,saldook
        truco="BUSCAS"
        formato = "%d/%m/%y"
        puntos=[0,0,0,0,0,0,0,0]
        vuelta = 0
        tx=0
        puni = 0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        
        pagosm = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
          
        root2.focus_set()
        root2.grab_set()
        
        
        root2.geometry("500x300+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        self.txtca_sem = Entry(root2,width=2,font=("Arial ",12))
        self.txtca_sem.bind("<Return>",self.buscasem)
        self.var = IntVar()
        
        radio1=Radiobutton(root2,variable=self.var , text=" Empleados Generales ",value=1)
        radio2=Radiobutton(root2,variable=self.var , text=" Empleados Historial ",value=2)
        radio3=Radiobutton(root2,variable=self.var , text="Huellas  ",value=3)
        radio4=Radiobutton(root2,variable=self.var , text="Etiquetas",value=4)
        radio5=Radiobutton(root2,variable=self.var , text="Hoja Reporte",value=5)
        radio1.grid(column=2,row =2)
        radio2.grid(column=2,row =3)
        radio3.grid(column=2,row =4)
        radio4.grid(column=2,row =5)
        radio5.grid(column=2,row =6)





        
        root2.deiconify()
        root2.title("BUSQUEDA DE INFORMACION  ")
        root2.wait_window(root2)
    
    def presuabc(self):
        global pagosm,pagosx,puntos
        
        tx=0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        tx2 = StringVar()
        pagosm = StringVar()
        pagospre = StringVar
        
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
        self.txten_cla = Entry(root2,textvariable=tx1,width=10,state='disabled')
        self.txten_cla.bind("<Return>",self.pagoge)
        self.txten_nom = Entry(root2,width=25,textvariable=pagosm,state='disabled')
        self.txten_nom.bind("<Return>",self.pagog)

        self.txten_pre = Entry(root2,width=25,textvariable=pagospre,state='disabled')
        self.txten_pre.bind("<Return>",self.presu1)

        self.txtca_car = Entry(root2,width=25,state='disabled')
        self.txtca_car.bind("<Return>",self.buscaa)
        #cacar = self.txtca_car.get()
        self.txten_sin = Entry(root2,width=25,state='disabled')
        self.txten_sin.bind("<Return>",self.presu1)

        
        root2.focus_set()
        root2.grab_set()
        self.txten_cla.delete(0,'end')
        self.txten_nom.delete(0,'end')
        root2.geometry("500x400+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        self.txten_cla.grid(column = 0 , row = 2)
        self.txten_nom.grid(column = 1 , row = 2)
        self.txten_pre.grid(column = 2 , row = 2)

        self.txtca_car.grid(column = 1 , row = 4)
        self.txten_sin.grid(column = 2 , row = 4)

        
        nbutton = Button(root2,text="Nuevo",fg="blue",command=self.pago1)
        nbutton.grid(column = 0,row = 7 )
        nbutton.configure(state="disabled")
        ebutton = Button(root2,text="Editar",fg="green",command=self.pago2)
        ebutton.grid(column = 1,row = 7 )
        self.bbutton = Button(root2,text="Eliminar",fg="red",command=self.pago3)
        self.bbutton.grid(column = 2,row = 7 )
        self.bbutton.configure(state="disabled")
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.grid(column = 3,row = 7 )
        
        lblmy = Label(root2,text=" Clave  ",font=("Arial ",16))
        lblmx = Label(root2,text=" Nombre ",font=("Arial ",16))
        lblmw = Label(root2,text=" Presupuesto ",font=("Arial ",16))
        lblmv = Label(root2,text=" Area ",font=("Arial ",16))
        lblmr = Label(root2,text=" Inicia en Sem : ",font=("Arial ",16))
        
        self.lista = Listbox(root2,height=12,width=50)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista.configure(yscrollcommand=self.scrollbar.set,state='disabled')

        self.lista.configure(state="normal")
        gano = 0
        self.lista.place(x=50, y = 160)    
        
           
        if truco == "TIPOABC" :
           root2.title("PRESUPUESTO TIPOS DE LABOR ABC)")
           
        
        lblmx.grid(column = 1, row = 1 )
        lblmy.grid(column = 0, row = 1 )
        lblmw.grid(column = 2, row = 1 )
        lblmv.grid(column = 1, row = 3 )
        lblmr.grid(column = 2, row = 3 )


        
        root2.deiconify()
 
        #txten_cla.configure(state='enabled')
        nbutton.focus()
        root2.wait_window(root2)

    def indiabc(self):
        global pagosm,pagosx,puntos,truco
        
        tx=0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        tx2 = StringVar()
        pagosm = StringVar()
        pagospre = StringVar
        
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
        self.txtin_cla = Entry(root2,textvariable=tx1,width=10,state='normal')
        self.txtin_cla.bind("<Return>",self.pagogi)
        self.txten_nom = Entry(root2,width=25,textvariable=pagosm,state='disabled')
        self.txten_nom.bind("<Return>",self.pagog)

        self.txten_pre = Entry(root2,width=25,textvariable=pagospre,state='disabled')
        self.txten_pre.bind("<Return>",self.presu1)

        self.txtca_car = Entry(root2,width=25,state='disabled')
        self.txtca_car.bind("<Return>",self.buscaa)
        #cacar = self.txtca_car.get()
        self.txten_sin = Entry(root2,width=25,state='disabled')
        self.txten_sin.bind("<Return>",self.presu1)

        
        root2.focus_set()
        root2.grab_set()
        self.txtin_cla.delete(0,'end')
        self.txten_nom.delete(0,'end')
        root2.geometry("500x400+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        self.txtin_cla.grid(column = 0 , row = 2)
        self.txten_nom.grid(column = 1 , row = 2)
        self.txten_pre.grid(column = 2 , row = 2)

        self.txtca_car.grid(column = 1 , row = 4)
        self.txten_sin.grid(column = 2 , row = 4)

        
        nbutton = Button(root2,text="Nuevo",fg="blue",command=self.pago1)
        nbutton.grid(column = 0,row = 7 )
        nbutton.configure(state="disabled")
        ebutton = Button(root2,text="Editar",fg="green",command=self.pago2)
        ebutton.grid(column = 1,row = 7 )
        ebutton.configure(state="disabled")
        self.bbutton = Button(root2,text="Eliminar",fg="red",command=self.pago3)
        self.bbutton.grid(column = 2,row = 7 )
        self.bbutton.configure(state="disabled")
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.grid(column = 3,row = 7 )
        
        lblmy = Label(root2,text=" Indicador ",font=("Arial ",16))
        lblmx = Label(root2,text=" Nombre ",font=("Arial ",16))
        lblmw = Label(root2,text=" Cantidad ",font=("Arial ",16))
        lblmv = Label(root2,text=" Area ",font=("Arial ",16))
        lblmr = Label(root2,text=" Inicia en Sem : ",font=("Arial ",16))
        
        self.lista = Listbox(root2,height=12,width=50)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista.configure(yscrollcommand=self.scrollbar.set,state='disabled')

        self.lista.configure(state="normal")
        gano = 0
        self.lista.place(x=50, y = 160)    
        
        truco="INDIABC"   
        if truco == "INDIABC" :
           root2.title("CAPTURA DE INDICADORES ABC)"+carp3)
           
  
        
        lblmx.grid(column = 1, row = 1 )
        lblmy.grid(column = 0, row = 1 )
        lblmw.grid(column = 2, row = 1 )
        lblmv.grid(column = 1, row = 3 )
        lblmr.grid(column = 2, row = 3 )


        
        root2.deiconify()
 
        #txten_cla.configure(state='enabled')
        nbutton.focus()
        root2.wait_window(root2)

    def cable(self):
        global pagosm,pagosx,truco,pagosha
        truco="CABLE"
        tx=0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        tx2 = StringVar()
        pagosm = StringVar()
        pagosha = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
        self.txten_cla = Entry(root2,textvariable=tx1,width=10,state='disabled')
        self.txten_cla.bind("<Return>",self.pagoge)
        self.txten_nom = Entry(root2,width=25,textvariable=pagosm,state='disabled')
        self.txten_has = Entry(root2,width=12,textvariable=pagosha,state='disabled')
        
        root2.focus_set()
        root2.grab_set()
        self.txten_cla.delete(0,'end')
        self.txten_nom.delete(0,'end')
        root2.geometry("500x400+150+100")
        root2.resizable(width=FALSE, height=FALSE)
        self.txten_cla.grid(column = 0 , row = 2)
        self.txten_nom.grid(column = 1 , row = 2)
        self.txten_has.grid(column = 2 , row = 2)
        nbutton = Button(root2,text="Nuevo",fg="blue",command=self.pago1)
        nbutton.grid(column = 0,row = 3 )
        ebutton = Button(root2,text="Editar",fg="green",command=self.pago2)
        ebutton.grid(column = 1,row = 3 )
        self.bbutton = Button(root2,text="Eliminar",fg="red",command=self.pago3)
        self.bbutton.grid(column = 2,row = 3 )
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.grid(column = 3,row = 3 )
        
        lblmy = Label(root2,text=" Cable  ",font=("Arial ",16))
        lblmx = Label(root2,text=" Nombre ",font=("Arial ",16))
        lblmh = Label(root2,text=" Has :",font=("Arial ",16))

        self.lista = Listbox(root2,height=15,width=50)
        self.scrollbar = Scrollbar(root2,orient="vertical",command=self.lista.yview)                                   
        #self.scrollbar.pack(side="right")
        self.lista.configure(yscrollcommand=self.scrollbar.set,state='disabled')
        

        if truco == "CABLE" :
           lblmz = Label(root2,text=" Area ",font=("Arial ",16))
           lblmz.grid(column = 3, row = 1 )
           #self.txtre_pag = Entry(root2,textvariable=tx2,width=10,state='disabled')
           #self.txtre_pag.bind("<Return>",self.repo)
           #self.txtre_pag.grid(column = 2 , row = 2)
           valores = []
           niko =basepro.execute("select * from COST ")
           for correcto in niko.fetchall():
               clmi = correcto[0]
               muy=str("%04d" % clmi) + " " + correcto[1]
               valores.append(muy)
                
           self.txtre_pag = ttk.Combobox(root2,width=12,values=valores,state='disabled')
           self.txtre_pag.bind('<<ComboboxSelected>>',self.repo)
           #combobox.bind('<<ComboboxSelected>>', handler)
           self.txtre_pag.grid(column = 3 , row = 2)
 


        root2.title("CABLES Y/O TABLAS "+carp3)
        self.actualiza()
 
 

        lblmx.grid(column = 1, row = 1 )
        lblmy.grid(column = 0, row = 1 )
        lblmh.grid(column = 2, row = 1 )
        
        root2.deiconify()
 
        #txten_cla.configure(state='enabled')
        nbutton.focus()
        root2.wait_window(root2)
        
    def diadia(self):
        niko =basepro.execute("select * from CALE  ")
        sema = int(self.txtca_sem.get())+2

        fechai = niko.fetchone()    
        anio=fechai[1]
        mes =fechai[2]
        dia =fechai[3]
        fecha=datetime(anio,mes,dia)
          
        fechaf=fecha
        semana = 1
        fechasss=[' ',' ',' ']
        for busla in range(1,sema+1) :
              fechai = fecha
              fechaf = fechai + timedelta(days=6)
              fecha =  fechaf + timedelta(days=1)
              # fechai,fechaf

        fechaac=fechai
        ar=1
        dale1=""
        salida="/LISTASOKSB/"+str(carpeta)+"/REPORTE/CATALOGO/COMI"+str(sema)
        salifi=open('%s.csv' % salida,'w')

        ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/formato"+str(sema)+".pdf"
        #canvas.setPageSize(landscape(letter))

        doc = canvas.Canvas(ryas,pagesize=landscape(letter))
        nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),EMPL.EM_NOM,empl.em_pat,empl.em_mat,EMPL.em_rep  from movi inner join empl on empl.em_cla = movi.mo_tra where mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_TRA order by em_rep,mo_tra " % (sembu,sembu))
        while fechaac <= fechaf :
              ncadena=datetime.strftime(fechaac, '%d/%m/%Y')
              fechasss.append(ncadena)
              fechasss.append(" ")
              fechaac = fechaac + timedelta(days=1)

        
    def formato(self):
        niko =basepro.execute("select * from CALE  ")
        sema = int(self.txtca_sem.get())+2

        fechai = niko.fetchone()    
        anio=fechai[1]
        mes =fechai[2]
        dia =fechai[3]
        fecha=datetime(anio,mes,dia)
          
        fechaf=fecha
        semana = 1
        fechasss=[' ',' ',' ']
        for busla in range(1,sema+1) :
              fechai = fecha
              fechaf = fechai + timedelta(days=6)
              fecha =  fechaf + timedelta(days=1)
              # fechai,fechaf

        fechaac=fechai
        ar=1
        dale1=""
        salida="/LISTASOKSB/"+str(carpeta)+"/REPORTE/CATALOGO/COMI"+str(sema)
        salifi=open('%s.csv' % salida,'w')

        ryas="/LISTASOKsb/"+str(carpeta)+"/REPORTE/catalogo/formato"+str(sema)+".pdf"
        #canvas.setPageSize(landscape(letter))

        doc = canvas.Canvas(ryas,pagesize=landscape(letter))
        nikeo =basepro.execute("select movi.mo_tra,sum(mo_gan),EMPL.EM_NOM,empl.em_pat,empl.em_mat,EMPL.em_rep  from movi inner join empl on empl.em_cla = movi.mo_tra where mo_sem >= '%s' and mo_sem<= '%s' GROUP BY MO_TRA order by em_rep,mo_tra " % (sembu,sembu))
        while fechaac <= fechaf :
                  
                  ncadena=datetime.strftime(fechaac, '%d/%m/%Y')
                  fechasss.append(ncadena)
                  fechasss.append(" ")
                  fechaac = fechaac + timedelta(days=1)

        fechasss.append(" ")
        fechasss.append(" ")
        fechasss.append(" ")
        fechasss.append(" ")
        fechasss.append(" ")
        nikoh =basepro.execute("select * from repo order by re_cla " )
        nume=['0']
        nome=['nada']
        for letra in nikoh.fetchall():
            nume.append(letra[1])
            
        pagina = 1    
        for salesale in nikeo.fetchall():
            nomep = salesale[2] + " " + salesale[3] + " " +salesale[4]
            doc.drawString( 200, 590, "SUPER BANANAS SPR DE RL")
            doc.drawString( 575, 590, "# "+str(pagina))
            pagina = pagina + 1
            ahora=int(salesale[5])
            #print ahora,type(ahora)
            doc.drawString( 5, 590, 'finca '+ str(ahora)+' '+nume[ahora])
            doc.drawString( 5, 560, 'num empleado  '+salesale[0])
            doc.drawString( 290, 560, nomep)
            salifi.write(salesale[0]+","+nomep)
            salifi.write("\n")  
        
        
            doc.drawString( 675, 590, 'sem : '+str(sema))
            doc.drawString( 575, 560, "del " +datetime.strftime(fechai, '%d/%m/%Y') )


            
            doc.drawString( 675, 560, "al "+datetime.strftime(fechaac - timedelta(days=1), '%d/%m/%Y') )
           
            
            doc.rect( 2,500 ,75,55 )
            doc.drawString( 5, 520, 'DIA')
            
            doc.rect( 77,500 ,145,55 )
            doc.drawString( 80, 520, 'NOMBRE DE LA LABOR')
            
            doc.rect( 225,500 ,75,55 )
            doc.drawString( 225, 520, 'CODIGO DE ')
            doc.drawString( 225, 500, 'LABOR ')
            
            doc.rect( 300,500 ,75,55 )
            doc.drawString( 300, 520, 'NUMERO ')
            doc.drawString( 300, 500, 'de CABLE ')
            
            doc.rect( 375,500 ,50,55 )
            doc.drawString( 375, 520, 'CARGO')

            doc.rect( 425,500 ,80,55 )
            doc.drawString( 425, 520, 'UNIDAD DE ')
            doc.drawString( 425, 500, 'medida ')

            doc.rect( 505,500 ,80,55 )
            doc.drawString( 505, 520, 'AVANCE POR ')
            doc.drawString( 505, 500, '  DIA ')

            doc.rect( 585,500 ,85,55 )
            doc.drawString( 585, 520, 'COSTO LABOR')

            doc.rect( 670,500 ,85,55 )
            doc.drawString( 675, 520, 'IMPORTE ')
            doc.drawString( 675, 500, 'DEL DIA')
            vlta=1
            dias=['1',' ',' ','domingo',' ','lunes',' ','martes',' ','miercoles',' ','jueves',' ','viernes',' ','sabado',' ','total',' ',' ',' ',' ']
            for h in range(500,75,-25)   :     
                are = vlta%2
                #print are,dias[vlta]
                if are == 0:
                    doc.rect( 2,h ,75,25 )
                else :
                    #ahora=datetime.strftime(fechasss[vlta],'%d').lstrip('0')
                    doc.drawString( 5, h+35, fechasss[vlta])
                    doc.drawString( 10, h+20, dias[vlta])
                    #doc.rect( 12,h ,65,12 )
                    
                doc.rect( 77,h ,145,25 )
                doc.rect( 225,h ,75,25 )
                doc.rect( 300,h ,75,25 )
                doc.rect( 375,h ,50,25 )
                doc.rect( 425,h ,80,25 )
                doc.rect( 505,h ,80,25 )
                doc.rect( 585,h ,85,25 )
                doc.rect( 670,h ,85,25 )
            
                vlta = vlta + 1
            doc.drawString( 12, h-25, 'nombre y firma del caporal')
            doc.showPage()
            salifi.close
        doc.save()
        
        
        
    def say_hi(self):
        print("hi there, everyone!")

    def createWidgets(self):
        self.QUIT = Button(self)
        self.QUIT["text"] = "QUIT"
        self.QUIT["fg"]   = "red"
        self.QUIT["command"] =  self.quit

        self.QUIT.pack({"side": "left"})

        self.hi_there = Button(self)
        self.hi_there["text"] = "Hello",
        self.hi_there["command"] = self.say_hi

        self.hi_there.pack({"side": "left"})

  

        
    def histori(self):
        
        global pagosm,pagosx,vuelta,puni,puntos,fecha,truco,saldook
        truco="LIST"
        formato = "%d/%m/%y"
        puntos=[0,0,0,0,0,0,0,0]
        vuelta = 0
        tx=0
        puni = 0
        pagosx=0
        #window.withdraw()
        root2 = Toplevel(root)
        # variables de captura
        tx = StringVar()
        tx1 = StringVar()
        sbutton = Button(root2,text="Salir",fg="black",command=root2.destroy)
        sbutton.grid(column = 3,row = 7 )
       
        pagosm = StringVar()
        tx1.set('nuevo')
        tx.set('empesamos')
        pagosm.set('pago nuevo')
          
        root2.focus_set()
        root2.grab_set()
        
        
        root2.geometry("500x300+150+100")
        root2.resizable(width=FALSE, height=FALSE)
     

        
        pbutton = Button(root2,text="CALCULO  ",fg="black",command=self.histoca)
        pbutton.grid(column = 1,row = 4 )

        
        root2.deiconify()
        root2.title("HISTORICO ")
        root2.wait_window(root2)

    def histoca(self):
        nikeo =basepro.execute("select movi.mo_tra, sum(mo_gan), EMPL.EM_NOM, empl.em_pat, empl.em_mat, EMPL.em_rep, movi.mo_sem,empl.em_ing from movi inner join empl on empl.em_cla = movi.mo_tra GROUP BY MO_TRA,mo_sem order by em_rep,mo_tra " )
        salida="/LISTASOKSB/"+str(carpeta)+"/REPORTE/exptxt/histo2"
        salifi=open('%s.csv' % salida,'w')
        una = "cero"
        cara= 1
        
        for row1 in nikeo.fetchall() :
            if una == "cero" :
               una = row1[0]
               vigencia=[]
               vara=0
               for ani in range(0,54):
                   vigencia.append(0)
                       
            if una == row1[0] :
                if cara == 1:
                   salifi.write(row1[0]+","+row1[2]+","+row1[3]+","+row1[4]+","+row1[7]+",")
                   cara = cara + 1
               
                semana=row1[6]
                vigencia[semana]=1
                vara = vara + row1[1]
                           
            else :
                salifi.write(str(vara)+",")
                for ani in range(1,53):
                    if vigencia[ani]==1 :
                       nanan=0
                    else :
                        salifi.write(str(ani)+"-")
                         
                salifi.write("\n")
                vigencia=[]
                vara=0
                for ani in range(0,54):
                   vigencia.append(0)

                salifi.write(row1[0]+","+row1[2]+","+row1[3]+","+row1[4]+","+row1[7]+",")
                cara = cara + 1
                vara = row1[1] 
                una = row1[0]
                semana=row1[6]
                vigencia[semana]=1

                #salifi.write(row1[0]+","+row1[2]+","+row1[3]+","+row1[4]+","+str(row1[1])+","+row1[5]+","+str(row1[6]))


        salifi.write(str(vara)+",")
        for ani in range(1,53):
                    if vigencia[ani]==1 :
                       nanan=0
                    else :
                        salifi.write(str(ani)+"-")
                         
        salifi.write("\n")

      
        
              
        salifi.close       
 
        
        
    def createMenus(self):
        root.geometry("500x400+100+50")
        menu = Menu(root)
        root.config(menu=menu)
        
        #root.title(" MANO DE OBRA  VERSION SQLlite+PY 1.0 -- actual ")
        
        accemenu = Menu(menu)
        menu.add_cascade(label="ACCESO ",menu=accemenu)
        accemenu.add_command(label=" ACCESO SISTEMA ", command=histo)
        
        filemenu = Menu(menu)
        menu.add_cascade(label="Empleados", menu=filemenu)
        filemenu.add_command(label=" Centros de Pago ", command=self.pago)
        filemenu.add_command(label=" Encargados ", command=self.enca)
        filemenu.add_command(label=" Trabajadores ", command=self.trab)
        filemenu.add_command(label=" COBROS ", command=self.trab)
        
        filemenu.add_separator()
        
        opermenu = Menu(menu)
        menu.add_cascade(label="Operacion", menu=opermenu)
        opermenu.add_command(label="Centro Costos", command=self.costo)
        opermenu.add_command(label="Tablas / Cables ", command=self.cable)
        opermenu.add_command(label="Tipos Labor", command=self.tipo)
        opermenu.add_command(label="Labores precios", command=self.labo)


        captmenu = Menu(menu)
        menu.add_cascade(label="Movimientos ", menu=captmenu)
        captmenu.add_command(label="Captura", command=self.capt1)
        captmenu.add_command(label="Descuentos", command=self.descu)
        captmenu.add_command(label="Preparacion", command=self.prepara)

        infomenu = Menu(menu)
        menu.add_cascade(label="Informes", menu=infomenu)
        infomenu.add_command(label="Cargos", command=self.dlabores)
        infomenu.add_command(label="Avances", command=self.alabores)

        infomenu.add_separator()
                
        infomenu.add_command(label="Presupuestos ABC", command=self.tipoabc)
        
        infomenu.add_command(label="Indicadores ABC", command=self.indiabc)
        infomenu.add_command(label="Costos ABC", command=self.costoabc)
        infomenu.add_separator()
        infomenu.add_command(label="Historico ", command=self.histori)
        
        
        utilmenu = Menu(menu)
        menu.add_cascade(label="Utilerias", menu=utilmenu)
        utilmenu.add_command(label="Actualiza Empleados v.cvs ", command=actual)
        utilmenu.add_command(label="Actualiza Labores  v.cvs ", command=actuala)
        utilmenu.add_command(label="Actualiza cargo a (costos)  v.cvs ", command=actuaco)
        utilmenu.add_separator()
        utilmenu.add_command(label="Carga Descuentos ", command=actuade)
        utilmenu.add_separator()
        utilmenu.add_command(label="Inicia semana 1  ", command=actuaan)
        utilmenu.add_separator()

        #lblX1 = Label(root,text=" SOFTARE AND PLUS VER 1.0 ACTUALIZACION 2019 ",font=("Arial ",18))
        #lblX1.grid(column=1, row= 1)
        
        
        #window.withdraw()
 


        helpmenu = Menu(menu)
        menu.add_cascade(label="Help", menu=helpmenu)
        helpmenu.add_command(label="About...", command=About)
        helpmenu.add_command(label="Salir ", command=root.quit)
  

    def __init__(self, master=None):
        
        Frame.__init__(self, master)

        
        self.pack()
        #self.createWidgets()
        self.createMenus()
        


root = Tk()
app = Application(master=root)
presa=0

app.mainloop()
   
root.destroy()
