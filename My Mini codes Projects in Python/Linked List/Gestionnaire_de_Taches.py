class Node:
    def __init__(self, title, description, statu):
        self.title = title
        self.description = description
        self.statu = statu
        self.next = None

class Listes_Taches:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_to_head(self, node):
        if self.head is None:
            self.head = self.tail = node
        else:
            node.next = self.head
            self.head = node

    def add_to_tail(self, node):
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def add_to_position(self, node, position):
        if position <= 0 or self.head is None:
            self.add_to_head(node)
            return

        pointer = self.head
        index = 0

        while pointer is not None and index < position - 1:
            pointer = pointer.next
            index += 1

        if pointer is None or pointer.next is None:  
            self.add_to_tail(node)
        else:
            node.next = pointer.next
            pointer.next = node
    
    def remove_task(self, title):
        if self.head is None: 
            print("La liste est vide, impossible de supprimer.")
            return

        pointer = self.head
        if pointer.title == title:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return

        pointer2 = None
        while pointer is not None and pointer.title != title:
            pointer2 = pointer
            pointer = pointer.next

        if pointer is None:
            print(f"Élément '{title}' non trouvé dans la liste.")
            return

        if pointer.next is None:
            self.tail = pointer2
            pointer2.next = None
        else:
            pointer2.next = pointer.next

    def show_liste(self):
        if self.head is None:
            print("La liste des tâches est vide.")
            return

        index = 1
        pointer = self.head
        while pointer is not None:
            print("-" * 20)    
            print(f"Tâche {index} : {pointer.title}")
            print(f"Description : {pointer.description}")
            print(f"Statut : {'Terminée' if pointer.statu else 'Non terminée'}")
            pointer = pointer.next
            index += 1

    def search(self, title):    
        pointer = self.head 
        while pointer is not None:
            if pointer.title == title:
                return pointer
            pointer = pointer.next
        print("Cette tâche n'existe pas.")
        return None

def main():
    taches = Listes_Taches()
    while True:
        choix = input("\n1. Ajouter une tâche\n2. Supprimer une tâche\n3. Afficher la liste des tâches\n4. Rechercher une tâche\n5. Quitter\nChoisissez une option : ")
        
        if choix == "1":
            while True:
                choix2 = input("\n1. Ajouter au début\n2. Ajouter à la fin\n3. Ajouter à une position spécifique\n4. Retour\nVotre choix : ")
                
                if choix2 == "4":
                    break

                titre = input("Titre de la tâche : ")
                description = input("Description : ")
                statu = input("Est-ce que cette tâche est terminée ? (o/n) : ").strip().lower() == 'o'
                tache = Node(titre, description, statu)

                if choix2 == "1":
                    taches.add_to_head(tache)
                elif choix2 == "2":
                    taches.add_to_tail(tache)
                elif choix2 == "3":
                    index = int(input("Position : "))
                    taches.add_to_position(tache, index)
                else:
                    print("Option invalide.")
        
        elif choix == "2":
            titre_a_supprimer = input("Titre de la tâche à supprimer : ")
            taches.remove_task(titre_a_supprimer)

        elif choix == "3":
            taches.show_liste()

        elif choix == "4":
            titre_recherche = input("Titre de la tâche à rechercher : ")
            tache = taches.search(titre_recherche)
            if tache:
                print("\nTâche trouvée :")
                print(f"Titre : {tache.title}")
                print(f"Description : {tache.description}")
                print(f"Statut : {'Terminée' if tache.statu else 'Non terminée'}")

        elif choix == "5":
            print("Programme terminé.")
            break

        else:
            print("Option invalide, veuillez réessayer.")

if __name__ == "__main__":
    main()
