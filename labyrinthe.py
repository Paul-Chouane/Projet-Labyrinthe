import random as rng

class Labyrinthe_rectangle:
	"""docstring for Labyrinthe"""

	def __init__(self, taille):
		self.taille_x, self.taille_y = taille
		self.nombre_sommet = self.taille_x * self.taille_y
		self.aretes = []

	def get_aretes(self):
		return self.aretes

	def is_arete(self, arete):
		if arete[0] < arete[1]:
			return (arete[0], arete[1]) in self.aretes
		return (arete[1], arete[0]) in self.aretes

	def get_taille(self):
		return (self.taille_x, self.taille_y)

	def coord_x_sommet(self, sommet_id):
		return sommet_id % self.taille_x

	def coord_y_sommet(self, sommet_id):
		return sommet_id // self.taille_x

	def id_coord(self, coord):
		return coord[0] + self.taille_x*coord[1]

	def get_distance_from(self, sommet_id):
		distances = [0 for _ in range(self.nombre_sommet)]
		dist = 0
		tete = [sommet_id]
		while len(tete):
			nouvelle_tete = []
			for i in tete:
				distances[i] = dist
				for v in self.sommets_voisins(i):
					if self.is_arete((i, v)) and not distances[v]:
						nouvelle_tete.append(v)
			tete = nouvelle_tete
			dist += 1
		repartition = [0 for i in range(dist)]
		for i in distances:
			repartition[i] += 1
		print(repartition)
		return distances


	def sommets_voisins(self, sommet_id):
		voisines = set()
		if self.coord_x_sommet(sommet_id) != 0:
			voisines.add(sommet_id - 1)
		if self.coord_x_sommet(sommet_id) != self.taille_x - 1:
			voisines.add(sommet_id + 1)
		if self.coord_y_sommet(sommet_id) != 0:
			voisines.add(sommet_id - self.taille_x)
		if self.coord_y_sommet(sommet_id) != self.taille_y - 1:
			voisines.add(sommet_id + self.taille_x)
		return voisines

	def regenerer_labyrinthe(self):
		self.aretes = []
		groupes = [({i}, self.sommets_voisins(i)) for i in range(self.nombre_sommet)] # structure : [({aretes du bloc}, {aretes voisine du bloc}),*]

		for _ in range(self.nombre_sommet-1):
			# ==== étape 1 ==== on choisit un bloc au hasard
			bloc_1_id = rng.randint(0, len(groupes)-1)
			bloc_1, sommets_voisins = groupes.pop(bloc_1_id)

			# ==== étape 2 ==== on choisit un voisins et le lien qui le relie au bloc
			voisine_cible = rng.choice(list(sommets_voisins))
			arete_lien = rng.choice(list(self.sommets_voisins(voisine_cible) & bloc_1))
			if arete_lien > voisine_cible:
				self.aretes.append((voisine_cible, arete_lien))
			else :
				self.aretes.append((arete_lien, voisine_cible))

			# ==== étape 3 ==== on le bloc corespondant à ce voisins
			bloc_2 = groupes[0][0]
			bloc_2_id = 0
			while not(voisine_cible in bloc_2):
				bloc_2_id += 1
				bloc_2 = groupes[bloc_2_id][0]


			# ==== étape 4 ==== on ajoute le nouveau lien et on fusionne les blocs
			nouveau_bloc = bloc_1 | bloc_2
			nouvelles_voisines = (sommets_voisins | groupes[bloc_2_id][1]) - nouveau_bloc

			groupes[bloc_2_id] = (nouveau_bloc, nouvelles_voisines)



















	def gen_lab_init(self):
		self.aretes = []
		self.groupes = [({i}, self.sommets_voisins(i)) for i in range(self.nombre_sommet)] # structure : [({aretes du bloc}, {aretes voisine du bloc}),*]

	def gen_labyrinthe_étape(self):
			# ==== étape 1 ==== on choisit un bloc au hasard
			bloc_1_id = rng.randint(0, len(self.groupes)-1)
			bloc_1, sommets_voisins = self.groupes.pop(bloc_1_id)

			# ==== étape 2 ==== on choisit un voisins et le lien qui le relie au bloc
			voisine_cible = rng.choice(list(sommets_voisins))
			arete_lien = rng.choice(list(self.sommets_voisins(voisine_cible) & bloc_1))
			if arete_lien > voisine_cible:
				self.aretes.append((voisine_cible, arete_lien))
			else :
				self.aretes.append((arete_lien, voisine_cible))

			# ==== étape 3 ==== on le bloc corespondant à ce voisins
			bloc_2 = self.groupes[0][0]
			bloc_2_id = 0
			while not(voisine_cible in bloc_2):
				bloc_2_id += 1
				bloc_2 = self.groupes[bloc_2_id][0]


			# ==== étape 4 ==== on ajoute le nouveau lien et on fusionne les blocs
			nouveau_bloc = bloc_1 | bloc_2
			nouvelles_voisines = (sommets_voisins | self.groupes[bloc_2_id][1]) - nouveau_bloc

			self.groupes[bloc_2_id] = (nouveau_bloc, nouvelles_voisines)



