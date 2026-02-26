from clases.alumnos import Alumno
from clases.profesores import Profesor
from clases.exalumnos import Exalumno

def main():
    al = Alumno()
    #al.leerDatosPersona()
    ##al.leerDatosAlumno()
    #al.MostrarDatosPersona()
    #al.mostrarDatosAlumno()
    
    #prof = Profesor()
    #prof.leerDatosProfesor()
    #prof.mostrarDatosProfesor()
    
    #Herencia multiple 
    exa= Exalumno()
    exa.leerDatosPersona()
    exa.leerDatosAlumno()
    exa.leerDatosProfesor()
    exa.leerDatosExalumno()
    print("************")
    exa.MostrarDatosPersona()
    exa.mostrarDatosAlumno()
    exa.mostrarDatosProfesor()
    exa.mostrarDatosExalumno()
    
if __name__ == "__main__":
    main()