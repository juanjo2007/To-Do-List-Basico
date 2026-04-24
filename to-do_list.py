#Hacer una To-do list

class Tareas:
    def __init__(self, descripcion):
        self.descripcion = descripcion
        self.completada = False

    def __str__(self):
        estado = "Completada" if self.completada else "No completada"
        return f"{self.descripcion} [{estado}]"
    
class SistemaTareas:
    def __init__(self):
        self.tareas = []

    def agregar_tarea(self):
        print("Agregar Tarea")

        descripcion = input("Agrega la descripción de la tarea: ")
        tarea = Tareas(descripcion)    
        self.tareas.append(tarea)
        print("Tarea agregada correctamente")

    def mostrar_tarea(self):
        print("Ver Tareas")

        if len(self.tareas) == 0:
            print("No hay tareas")
            return

        for tarea in self.tareas:
            print(tarea)

    def completar_tarea(self):
        print("Completar Tarea")

        completar = int(input("¿Que tarea desea completar?: "))

        for i, tarea in enumerate(self.tareas, 1):
            if completar == i:
                tarea.completada = True
                print("Tarea completada, felicidades")
                return
        print("Número inválido")

    def eliminar_tarea(self):
        print("Eliminar tarea") 

        eliminar = int(input("¿Qué tarea desea eliminar?: "))

        for i, tarea in enumerate(self.tareas, 1):
            if eliminar == i:
                self.tareas.remove(tarea)
                print("Tarea eliminada correctamente")
                return
        print("Número inválido")    

class Menu:
    def __init__(self):
        self.sistema = SistemaTareas()

    def mostrar_menu(self):    
        while True:
            print("1. Agregar Tarea")
            print("2. Ver Tareas")
            print("3. Completar Tarea")
            print("4. Eliminar Tarea")
            print("5. Salir")

            op = input("Ingrese la opción que desee: ")
            if op == "1":
                self.sistema.agregar_tarea()
            elif op == "2":
                self.sistema.mostrar_tarea()
            elif op == "3":
                self.sistema.completar_tarea()
            elif op == "4":
                self.sistema.eliminar_tarea()    
            elif op == "5":
                print("Saliendo...")
                break    
            else:
                print("Opción inválida\n")
if __name__ == "__main__":
    menu = Menu()
    menu.mostrar_menu()                

