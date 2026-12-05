from controllers.arbitro_controller import ArbitroController
from controllers.asistenciaentrenamiento_controller import AsistenciaEntrenamientoController
from controllers.competicion_controller import CompeticionController
from controllers.disciplinadeportiva_controller import DisciplinaDeportivaController
from controllers.entrenador_controller import EntrenadorController
from controllers.entrenadorequipo_controller import EntrenadorEquipoController
from controllers.entrenamiento_controller import EntrenamientoController

from menus import mostrar_menu_principal, seleccionar_opcion


class MenuController:

    def __init__(self, conexion):
        self.conexion = conexion

        self.controladores = {
            1: ArbitroController,
            2: AsistenciaEntrenamientoController,
            3: CompeticionController,
            4: DisciplinaDeportivaController,
            5: EntrenadorController,
            6: EntrenadorEquipoController,
            7: EntrenamientoController
        }

    def mostrar_menu(self):
        while True:
            mostrar_menu_principal()
            opcion = seleccionar_opcion()

            if opcion == 8:
                print("\nSaliendo del sistema SPORTCLUB...")
                break

            controlador_clase = self.controladores[opcion]

            controlador = controlador_clase(self.conexion)
            controlador.ejecutar()