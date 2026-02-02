import openpyxl

#same data
file=r"C:\Users\nazri\OneDrive\Documents\SelTest Doc\testdata.xlsx"
workbook=openpyxl.load_workbook(file)
sheet=workbook['Data'] # put sheet name here
#sheet=workbook.active --> if only have one sheet can use this (get active sheet)

for r in range(1,6): #create 5 rows cause in range it -1
    for c in range(1,4): #create 3 columns cause in range it -1
        sheet.cell(r,c).value='Hello'

workbook.save(file) #save the data in excel