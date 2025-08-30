class Profesor {
    String nombre;

    Profesor(String nombre) {
        this.nombre = nombre;
    }
}

class Estudiante {
    String nombre;

    Estudiante(String nombre) {
        this.nombre = nombre;
    }
}

class Curso {
    String nombre;
    Profesor profesor;

    Curso(String nombre) {
        this.nombre = nombre;
    }

    void asignarProfesor(Profesor profe) {
        this.profesor = profe;
    }
}

class Inscripcion {
    Estudiante estudiante;
    Curso curso;
    String estado;

    Inscripcion(Estudiante estudiante, Curso curso) {
        this.estudiante = estudiante;
        this.curso = curso;
        this.estado = "Activa";
    }

    void cancelar() {
        this.estado = "Cancelada";
    }
}

public class Main {
    public static void main(String[] args) {
        // Crear profesor
        Profesor profe = new Profesor("Carlos");

        // Crear curso
        Curso curso = new Curso("Programación");
        curso.asignarProfesor(profe);

        // Crear estudiantes
        Estudiante est1 = new Estudiante("Ana");
        Estudiante est2 = new Estudiante("Luis");

        // Inscribir estudiantes
        Inscripcion insc1 = new Inscripcion(est1, curso);
        Inscripcion insc2 = new Inscripcion(est2, curso);

        // Cancelar inscripción de Luis
        insc2.cancelar();

        // Mostrar resultados
        System.out.println("Curso: " + curso.nombre + " | Profesor: " + curso.profesor.nombre);
        System.out.println("Estudiante: " + insc1.estudiante.nombre + " | Estado: " + insc1.estado);
        System.out.println("Estudiante: " + insc2.estudiante.nombre + " | Estado: " + insc2.estado);
    }
}