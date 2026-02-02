import openpyxl

#File-->Workbook-->Sheets-->Rows-->Cells
file=r"C:\Users\nazri\OneDrive\Documents\SelTest Doc\data.xlsx"
workbook=openpyxl.load_workbook(file)
sheet=workbook['Sheet1']

rows=sheet.max_row #count number of rows in excel sheet
cols=sheet.max_column #count number of columns in excel sheet

#reading all the rows and columns from excel sheet
for row in range(1,rows+1):
    for col in range(1,cols+1):
        print(sheet.cell(row,col).value,end='     ')
    print()