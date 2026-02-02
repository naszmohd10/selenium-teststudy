import openpyxl

#multiple data
file=r"C:\Users\nazri\OneDrive\Documents\SelTest Doc\testdata1.xlsx"
workbook=openpyxl.load_workbook(file)
sheet=workbook['Mdata'] # put sheet name here
#sheet=workbook.active --> if only have one sheet can use this (get active sheet)

sheet.cell(1,1).value="Name"
sheet.cell(1,2).value="ID"
sheet.cell(1,3).value="Age"

sheet.cell(2,1).value="Smith"
sheet.cell(2,2).value=123
sheet.cell(2,3).value=22

sheet.cell(3,1).value="John"
sheet.cell(3,2).value=456
sheet.cell(3,3).value=26

sheet.cell(4,1).value="David"
sheet.cell(4,2).value=789
sheet.cell(4,3).value=28

sheet.cell(5,1).value="Adam"
sheet.cell(5,2).value=101
sheet.cell(5,3).value=23

workbook.save(file) #save the data in excel