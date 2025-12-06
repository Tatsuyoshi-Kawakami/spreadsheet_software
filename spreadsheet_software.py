import tkinter as tk
import sqlite3

conn = sqlite3.connect("data.db")
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS data(id INTEGER PRIMARY KEY AUTOINCREMENT, cell_1 TEXT, cell_2 TEXT, cell_3 TEXT, cell_4 TEXT, cell_5 TEXT)")
conn.commit()

cur.execute("SELECT COUNT(*) FROM data")
result = 0
row = cur.fetchone()
result = row[0]

if result < 1:
	cur.execute("INSERT INTO data(cell_1, cell_2, cell_3, cell_4, cell_5) VALUES(?, ?, ?, ?, ?)", [0, 0, 0, 0, 0])
	cur.execute("INSERT INTO data(cell_1, cell_2, cell_3, cell_4, cell_5) VALUES(?, ?, ?, ?, ?)", [0, 0, 0, 0, 0])
	cur.execute("INSERT INTO data(cell_1, cell_2, cell_3, cell_4, cell_5) VALUES(?, ?, ?, ?, ?)", [0, 0, 0, 0, 0])
	cur.execute("INSERT INTO data(cell_1, cell_2, cell_3, cell_4, cell_5) VALUES(?, ?, ?, ?, ?)", [0, 0, 0, 0, 0])
	cur.execute("INSERT INTO data(cell_1, cell_2, cell_3, cell_4, cell_5) VALUES(?, ?, ?, ?, ?)", [0, 0, 0, 0, 0])
	cur.execute("INSERT INTO data(cell_1, cell_2, cell_3, cell_4, cell_5) VALUES(?, ?, ?, ?, ?)", [0, 0, 0, 0, 0])
	cur.execute("INSERT INTO data(cell_1, cell_2, cell_3, cell_4, cell_5) VALUES(?, ?, ?, ?, ?)", [0, 0, 0, 0, 0])
	cur.execute("INSERT INTO data(cell_1, cell_2, cell_3, cell_4, cell_5) VALUES(?, ?, ?, ?, ?)", [0, 0, 0, 0, 0])
	cur.execute("INSERT INTO data(cell_1, cell_2, cell_3, cell_4, cell_5) VALUES(?, ?, ?, ?, ?)", [0, 0, 0, 0, 0])
	conn.commit()

data = [[0] * 11 for i in range(11)]
cur.execute("SELECT * FROM data")
j=0
for row in cur:
	data[j][0] = row[1]
	data[j][1] = row[2]
	data[j][2] = row[3]
	data[j][3] = row[4]
	data[j][4] = row[5]
	j+=1

def button_save_click():
	cell_A1_update = cell_A1.get()
	cell_B1_update = cell_B1.get()
	cell_C1_update = cell_C1.get()
	cell_D1_update = cell_D1.get()
	cell_E1_update = cell_E1.get()
	cell_A2_update = cell_A2.get()
	cell_B2_update = cell_B2.get()
	cell_C2_update = cell_C2.get()
	cell_D2_update = cell_D2.get()
	cell_E2_update = cell_E2.get()
	cell_A3_update = cell_A3.get()
	cell_B3_update = cell_B3.get()
	cell_C3_update = cell_C3.get()
	cell_D3_update = cell_D3.get()
	cell_E3_update = cell_E3.get()
	cell_A4_update = cell_A4.get()
	cell_B4_update = cell_B4.get()
	cell_C4_update = cell_C4.get()
	cell_D4_update = cell_D4.get()
	cell_E4_update = cell_E4.get()
	cell_A5_update = cell_A5.get()
	cell_B5_update = cell_B5.get()
	cell_C5_update = cell_C5.get()
	cell_D5_update = cell_D5.get()
	cell_E5_update = cell_E5.get()
	cell_A6_update = cell_A6.get()
	cell_B6_update = cell_B6.get()
	cell_C6_update = cell_C6.get()
	cell_D6_update = cell_D6.get()
	cell_E6_update = cell_E6.get()
	cell_A7_update = cell_A7.get()
	cell_B7_update = cell_B7.get()
	cell_C7_update = cell_C7.get()
	cell_D7_update = cell_D7.get()
	cell_E7_update = cell_E7.get()
	cell_A8_update = cell_A8.get()
	cell_B8_update = cell_B8.get()
	cell_C8_update = cell_C8.get()
	cell_D8_update = cell_D8.get()
	cell_E8_update = cell_E8.get()
	cell_A9_update = cell_A9.get()
	cell_B9_update = cell_B9.get()
	cell_C9_update = cell_C9.get()
	cell_D9_update = cell_D9.get()
	cell_E9_update = cell_E9.get()
	cur.execute("UPDATE data SET cell_1 = ?, cell_2 = ?, cell_3 = ?, cell_4 = ?, cell_5 = ? WHERE id = ?", [cell_A1_update, cell_B1_update, cell_C1_update, cell_D1_update, cell_E1_update, 1])
	cur.execute("UPDATE data SET cell_1 = ?, cell_2 = ?, cell_3 = ?, cell_4 = ?, cell_5 = ? WHERE id = ?", [cell_A2_update, cell_B2_update, cell_C2_update, cell_D2_update, cell_E2_update, 2])
	cur.execute("UPDATE data SET cell_1 = ?, cell_2 = ?, cell_3 = ?, cell_4 = ?, cell_5 = ? WHERE id = ?", [cell_A3_update, cell_B3_update, cell_C3_update, cell_D3_update, cell_E3_update, 3])
	cur.execute("UPDATE data SET cell_1 = ?, cell_2 = ?, cell_3 = ?, cell_4 = ?, cell_5 = ? WHERE id = ?", [cell_A4_update, cell_B4_update, cell_C4_update, cell_D4_update, cell_E4_update, 4])
	cur.execute("UPDATE data SET cell_1 = ?, cell_2 = ?, cell_3 = ?, cell_4 = ?, cell_5 = ? WHERE id = ?", [cell_A5_update, cell_B5_update, cell_C5_update, cell_D5_update, cell_E5_update, 5])
	cur.execute("UPDATE data SET cell_1 = ?, cell_2 = ?, cell_3 = ?, cell_4 = ?, cell_5 = ? WHERE id = ?", [cell_A6_update, cell_B6_update, cell_C6_update, cell_D6_update, cell_E6_update, 6])
	cur.execute("UPDATE data SET cell_1 = ?, cell_2 = ?, cell_3 = ?, cell_4 = ?, cell_5 = ? WHERE id = ?", [cell_A7_update, cell_B7_update, cell_C7_update, cell_D7_update, cell_E7_update, 7])
	cur.execute("UPDATE data SET cell_1 = ?, cell_2 = ?, cell_3 = ?, cell_4 = ?, cell_5 = ? WHERE id = ?", [cell_A8_update, cell_B8_update, cell_C8_update, cell_D8_update, cell_E8_update, 8])
	cur.execute("UPDATE data SET cell_1 = ?, cell_2 = ?, cell_3 = ?, cell_4 = ?, cell_5 = ? WHERE id = ?", [cell_A9_update, cell_B9_update, cell_C9_update, cell_D9_update, cell_E9_update, 9])
	conn.commit()

def button_update_click():
	pass
	
root = tk.Tk()
root.title("Spreadsheet software")
root.geometry("390x255")

button_save = tk.Button(text="保存", command=button_save_click)
button_save.place(x=10, y=10)

button_update = tk.Button(text="更新", command=button_update_click)
button_update.place(x=50, y=10)

label_1 = tk.Label(text="1")
label_1.place(x=10, y=58)
label_2 = tk.Label(text="2")
label_2.place(x=10, y=78)
label_3 = tk.Label(text="3")
label_3.place(x=10, y=98)
label_4 = tk.Label(text="4")
label_4.place(x=10, y=118)
label_5 = tk.Label(text="5")
label_5.place(x=10, y=138)
label_6 = tk.Label(text="6")
label_6.place(x=10, y=158)
label_7 = tk.Label(text="7")
label_7.place(x=10, y=178)
label_8 = tk.Label(text="8")
label_8.place(x=10, y=198)
label_9 = tk.Label(text="9")
label_9.place(x=10, y=218)

label_A = tk.Label(text="A")
label_A.place(x=55, y=40)
label_B = tk.Label(text="B")
label_B.place(x=125, y=40)
label_C = tk.Label(text="C")
label_C.place(x=195, y=40)
label_D = tk.Label(text="D")
label_D.place(x=265, y=40)
label_E = tk.Label(text="E")
label_E.place(x=335, y=40)

cell_A1 = tk.Entry(width=10)
cell_A1.place(x=30, y=60)
cell_A1_value = data[0][0]
if cell_A1_value == "0":
	cell_A1_value = ""
cell_A1.delete(0, tk.END)
cell_A1.insert(tk.END, cell_A1_value)

cell_A2 = tk.Entry(width=10)
cell_A2.place(x=30, y=80)
cell_A2_value = data[1][0]
if cell_A2_value == "0":
	cell_A2_value = ""
cell_A2.delete(0, tk.END)
cell_A2.insert(tk.END, cell_A2_value)

cell_A3 = tk.Entry(width=10)
cell_A3.place(x=30, y=100)
cell_A3_value = data[2][0]
if cell_A3_value == "0":
	cell_A3_value = ""
cell_A3.delete(0, tk.END)
cell_A3.insert(tk.END, cell_A3_value)

cell_A4 = tk.Entry(width=10)
cell_A4.place(x=30, y=120)
cell_A4_value = data[3][0]
if cell_A4_value == "0":
	cell_A4_value = ""
cell_A4.delete(0, tk.END)
cell_A4.insert(tk.END, cell_A4_value)

cell_A5 = tk.Entry(width=10)
cell_A5.place(x=30, y=140)
cell_A5_value = data[4][0]
if cell_A5_value == "0":
	cell_A5_value = ""
cell_A5.delete(0, tk.END)
cell_A5.insert(tk.END, cell_A5_value)

cell_A6 = tk.Entry(width=10)
cell_A6.place(x=30, y=160)
cell_A6_value = data[5][0]
if cell_A6_value == "0":
	cell_A6_value = ""
cell_A6.delete(0, tk.END)
cell_A6.insert(tk.END, cell_A6_value)

cell_A7 = tk.Entry(width=10)
cell_A7.place(x=30, y=180)
cell_A7_value = data[6][0]
if cell_A7_value == "0":
	cell_A7_value = ""
cell_A7.delete(0, tk.END)
cell_A7.insert(tk.END, cell_A7_value)

cell_A8 = tk.Entry(width=10)
cell_A8.place(x=30, y=200)
cell_A8_value = data[7][0]
if cell_A8_value == "0":
	cell_A8_value = ""
cell_A8.delete(0, tk.END)
cell_A8.insert(tk.END, cell_A8_value)

cell_A9 = tk.Entry(width=10)
cell_A9.place(x=30, y=220)
cell_A9_value = data[8][0]
if cell_A9_value == "0":
	cell_A9_value = ""
cell_A9.delete(0, tk.END)
cell_A9.insert(tk.END, cell_A9_value)

cell_B1 = tk.Entry(width=10)
cell_B1.place(x=100, y=60)
cell_B1_value = data[0][1]
if cell_B1_value == "0":
	cell_B1_value = ""
cell_B1.delete(0, tk.END)
cell_B1.insert(tk.END, cell_B1_value)

cell_B2 = tk.Entry(width=10)
cell_B2.place(x=100, y=80)
cell_B2_value = data[1][1]
if cell_B2_value == "0":
	cell_B2_value = ""
cell_B2.delete(0, tk.END)
cell_B2.insert(tk.END, cell_B2_value)

cell_B3 = tk.Entry(width=10)
cell_B3.place(x=100, y=100)
cell_B3_value = data[2][1]
if cell_B3_value == "0":
	cell_B3_value = ""
cell_B3.delete(0, tk.END)
cell_B3.insert(tk.END, cell_B3_value)

cell_B4 = tk.Entry(width=10)
cell_B4.place(x=100, y=120)
cell_B4_value = data[3][1]
if cell_B4_value == "0":
	cell_B4_value = ""
cell_B4.delete(0, tk.END)
cell_B4.insert(tk.END, cell_B4_value)

cell_B5 = tk.Entry(width=10)
cell_B5.place(x=100, y=140)
cell_B5_value = data[4][1]
if cell_B5_value == "0":
	cell_B5_value = ""
cell_B5.delete(0, tk.END)
cell_B5.insert(tk.END, cell_B5_value)

cell_B6 = tk.Entry(width=10)
cell_B6.place(x=100, y=160)
cell_B6_value = data[5][1]
if cell_B6_value == "0":
	cell_B6_value = ""
cell_B6.delete(0, tk.END)
cell_B6.insert(tk.END, cell_B6_value)

cell_B7 = tk.Entry(width=10)
cell_B7.place(x=100, y=180)
cell_B7_value = data[6][1]
if cell_B7_value == "0":
	cell_B7_value = ""
cell_B7.delete(0, tk.END)
cell_B7.insert(tk.END, cell_B7_value)

cell_B8 = tk.Entry(width=10)
cell_B8.place(x=100, y=200)
cell_B8_value = data[7][1]
if cell_B8_value == "0":
	cell_B8_value = ""
cell_B8.delete(0, tk.END)
cell_B8.insert(tk.END, cell_B8_value)

cell_B9 = tk.Entry(width=10)
cell_B9.place(x=100, y=220)
cell_B9_value = data[8][1]
if cell_B9_value == "0":
	cell_B9_value = ""
cell_B9.delete(0, tk.END)
cell_B9.insert(tk.END, cell_B9_value)

cell_C1 = tk.Entry(width=10)
cell_C1.place(x=170, y=60)
cell_C1_value = data[0][2]
if cell_C1_value == "0":
	cell_C1_value = ""
cell_C1.delete(0, tk.END)
cell_C1.insert(tk.END, cell_C1_value)

cell_C2 = tk.Entry(width=10)
cell_C2.place(x=170, y=80)
cell_C2_value = data[1][2]
if cell_C2_value == "0":
	cell_C2_value = ""
cell_C2.delete(0, tk.END)
cell_C2.insert(tk.END, cell_C2_value)

cell_C3 = tk.Entry(width=10)
cell_C3.place(x=170, y=100)
cell_C3_value = data[2][2]
if cell_C3_value == "0":
	cell_C3_value = ""
cell_C3.delete(0, tk.END)
cell_C3.insert(tk.END, cell_C3_value)

cell_C4 = tk.Entry(width=10)
cell_C4.place(x=170, y=120)
cell_C4_value = data[3][2]
if cell_C4_value == "0":
	cell_C4_value = ""
cell_C4.delete(0, tk.END)
cell_C4.insert(tk.END, cell_C4_value)

cell_C5 = tk.Entry(width=10)
cell_C5.place(x=170, y=140)
cell_C5_value = data[4][2]
if cell_C5_value == "0":
	cell_C5_value = ""
cell_C5.delete(0, tk.END)
cell_C5.insert(tk.END, cell_C5_value)

cell_C6 = tk.Entry(width=10)
cell_C6.place(x=170, y=160)
cell_C6_value = data[5][2]
if cell_C6_value == "0":
	cell_C6_value = ""
cell_C6.delete(0, tk.END)
cell_C6.insert(tk.END, cell_C6_value)

cell_C7 = tk.Entry(width=10)
cell_C7.place(x=170, y=180)
cell_C7_value = data[6][2]
if cell_C7_value == "0":
	cell_C7_value = ""
cell_C7.delete(0, tk.END)
cell_C7.insert(tk.END, cell_C7_value)

cell_C8 = tk.Entry(width=10)
cell_C8.place(x=170, y=200)
cell_C8_value = data[7][2]
if cell_C8_value == "0":
	cell_C8_value = ""
cell_C8.delete(0, tk.END)
cell_C8.insert(tk.END, cell_C8_value)

cell_C9 = tk.Entry(width=10)
cell_C9.place(x=170, y=220)
cell_C9_value = data[8][2]
if cell_C9_value == "0":
	cell_C9_value = ""
cell_C9.delete(0, tk.END)
cell_C9.insert(tk.END, cell_C9_value)

cell_D1 = tk.Entry(width=10)
cell_D1.place(x=240, y=60)
cell_D1_value = data[0][3]
if cell_D1_value == "0":
	cell_D1_value = ""
cell_D1.delete(0, tk.END)
cell_D1.insert(tk.END, cell_D1_value)

cell_D2 = tk.Entry(width=10)
cell_D2.place(x=240, y=80)
cell_D2_value = data[1][3]
if cell_D2_value == "0":
	cell_D2_value = ""
cell_D2.delete(0, tk.END)
cell_D2.insert(tk.END, cell_D2_value)

cell_D3 = tk.Entry(width=10)
cell_D3.place(x=240, y=100)
cell_D3_value = data[2][3]
if cell_D3_value == "0":
	cell_D3_value = ""
cell_D3.delete(0, tk.END)
cell_D3.insert(tk.END, cell_D3_value)

cell_D4 = tk.Entry(width=10)
cell_D4.place(x=240, y=120)
cell_D4_value = data[3][3]
if cell_D4_value == "0":
	cell_D4_value = ""
cell_D4.delete(0, tk.END)
cell_D4.insert(tk.END, cell_D4_value)

cell_D5 = tk.Entry(width=10)
cell_D5.place(x=240, y=140)
cell_D5_value = data[4][3]
if cell_D5_value == "0":
	cell_D5_value = ""
cell_D5.delete(0, tk.END)
cell_D5.insert(tk.END, cell_D5_value)

cell_D6 = tk.Entry(width=10)
cell_D6.place(x=240, y=160)
cell_D6_value = data[5][3]
if cell_D6_value == "0":
	cell_D6_value = ""
cell_D6.delete(0, tk.END)
cell_D6.insert(tk.END, cell_D6_value)

cell_D7 = tk.Entry(width=10)
cell_D7.place(x=240, y=180)
cell_D7_value = data[6][3]
if cell_D7_value == "0":
	cell_D7_value = ""
cell_D7.delete(0, tk.END)
cell_D7.insert(tk.END, cell_D7_value)

cell_D8 = tk.Entry(width=10)
cell_D8.place(x=240, y=200)
cell_D8_value = data[7][3]
if cell_D8_value == "0":
	cell_D8_value = ""
cell_D8.delete(0, tk.END)
cell_D8.insert(tk.END, cell_D8_value)

cell_D9 = tk.Entry(width=10)
cell_D9.place(x=240, y=220)
cell_D9_value = data[8][3]
if cell_D9_value == "0":
	cell_D9_value = ""
cell_D9.delete(0, tk.END)
cell_D9.insert(tk.END, cell_D9_value)

cell_E1 = tk.Entry(width=10)
cell_E1.place(x=310, y=60)
cell_E1_value = data[0][4]
if cell_E1_value == "0":
	cell_E1_value = ""
cell_E1.delete(0, tk.END)
cell_E1.insert(tk.END, cell_E1_value)

cell_E2 = tk.Entry(width=10)
cell_E2.place(x=310, y=80)
cell_E2_value = data[1][4]
if cell_E2_value == "0":
	cell_E2_value = ""
cell_E2.delete(0, tk.END)
cell_E2.insert(tk.END, cell_E2_value)

cell_E3 = tk.Entry(width=10)
cell_E3.place(x=310, y=100)
cell_E3_value = data[2][4]
if cell_E3_value == "0":
	cell_E3_value = ""
cell_E3.delete(0, tk.END)
cell_E3.insert(tk.END, cell_E3_value)

cell_E4 = tk.Entry(width=10)
cell_E4.place(x=310, y=120)
cell_E4_value = data[3][4]
if cell_E4_value == "0":
	cell_E4_value = ""
cell_E4.delete(0, tk.END)
cell_E4.insert(tk.END, cell_E4_value)

cell_E5 = tk.Entry(width=10)
cell_E5.place(x=310, y=140)
cell_E5_value = data[4][4]
if cell_E5_value == "0":
	cell_E5_value = ""
cell_E5.delete(0, tk.END)
cell_E5.insert(tk.END, cell_E5_value)

cell_E6 = tk.Entry(width=10)
cell_E6.place(x=310, y=160)
cell_E6_value = data[5][4]
if cell_E6_value == "0":
	cell_E6_value = ""
cell_E6.delete(0, tk.END)
cell_E6.insert(tk.END, cell_E6_value)

cell_E7 = tk.Entry(width=10)
cell_E7.place(x=310, y=180)
cell_E7_value = data[6][4]
if cell_E7_value == "0":
	cell_E7_value = ""
cell_E7.delete(0, tk.END)
cell_E7.insert(tk.END, cell_E7_value)

cell_E8 = tk.Entry(width=10)
cell_E8.place(x=310, y=200)
cell_E8_value = data[7][4]
if cell_E8_value == "0":
	cell_E8_value = ""
cell_E8.delete(0, tk.END)
cell_E8.insert(tk.END, cell_E8_value)

cell_E9 = tk.Entry(width=10)
cell_E9.place(x=310, y=220)
cell_E9_value = data[8][4]
if cell_E9_value == "0":
	cell_E9_value = ""
cell_E9.delete(0, tk.END)
cell_E9.insert(tk.END, cell_E9_value)

root.mainloop()
conn.close()
