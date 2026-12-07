import tkinter as tk
from labyrinthe import Labyrinthe_rectangle

class Labyrinthe_Canva(tk.Canvas):
	"""docstring for Canva"""
	def __init__(self, master, labyrinthe, **kwargs):
		super().__init__(master, **kwargs)
		self.change_labyrinthe(labyrinthe)
		self.mon_labyrinthe.gen_lab_init()

	def change_labyrinthe(self, labyrinthe):
		self.mon_labyrinthe = labyrinthe
		self.delete("all")

	def redessiner(self):
		self.redessiner_rectangle()

	def redessiner_rectangle(self):
		self.delete("all")
		t = self.mon_labyrinthe.get_taille()
		aretes = self.mon_labyrinthe.get_aretes()

		dx = min((self.winfo_reqwidth() - 10) / t[0], (self.winfo_reqheight() - 10) / t[1])

		sommet_id = 0
		for iy in range(t[1]):
			for ix in range(t[0]):
				x, y = 5 + (ix+1)*dx, 5 + (iy+1)*dx
				if (sommet_id, sommet_id + 1) not in aretes:
					canvas.create_line(x, y, x, y-dx, fill="black", width=2)
				if (sommet_id, sommet_id + t[0]) not in aretes:
					canvas.create_line(x, y, x-dx, y, fill="black", width=2)
				sommet_id += 1

		canvas.create_line(5, 5, 5, 5 + t[1]*dx, fill="black", width=2)
		canvas.create_line(5, 5, 5 + t[0]*dx, 5, fill="black", width=2)

	def redessiner_cercle(self):
		print(self.mon_labyrinthe.get_distance_from(0))

	def suivant(self):
		for _ in range(20):
			self.mon_labyrinthe.gen_labyrinthe_étape()
		self.redessiner()




















if __name__=="__main__":
	fenetre = tk.Tk()
	fenetre.title("Exemple Canvas")

	mon_labyrinthe = Labyrinthe_rectangle((40,30))
	mon_labyrinthe.regenerer_labyrinthe()

	canvas = Labyrinthe_Canva(fenetre, mon_labyrinthe, width=800, height=600, bg="white")
	canvas.mon_labyrinthe.regenerer_labyrinthe()
	canvas.redessiner_cercle()
	canvas.redessiner()
	canvas.pack()

	def suivant():
		canvas.suivant()
		fenetre.after(10, suivant)

	bouton = tk.Button(fenetre, text="suivant", command=suivant)
	bouton.pack()

	print(canvas.mon_labyrinthe.aretes)

	fenetre.mainloop()

