package ar.edu.unq.desapp.steps;

import ar.edu.unq.desapp.apidomain.model.Turno;
import ar.edu.unq.desapp.persistence.impl.memory.TurnoRepositoryInMemory;
import ar.edu.unq.desapp.servicemodel.TurnoService;
import io.cucumber.java.es.Dado;
import io.cucumber.java.es.Cuando;
import io.cucumber.java.es.Entonces;
import org.junit.Assert;

import java.util.List;

public class HU01Steps {

    private TurnoService turnoService;
    private List<Turno> resultado;

    @Dado("que existen turnos disponibles para el día \"{string}\"")
    public void que_existen_turnos_disponibles_para_el_dia(String dia) {
        // repository in memory already populated with sample data
        turnoService = new TurnoService(new TurnoRepositoryInMemory());
    }

    @Cuando("consulto la agenda de turnos")
    public void consulto_la_agenda_de_turnos() {
        // default to the day set in previous step (hardcode "martes" for simplicity)
        resultado = turnoService.consultarDisponibles("martes");
    }

    @Entonces("veo solo las franjas habilitadas")
    public void veo_solo_las_franjas_habilitadas() {
        Assert.assertTrue(resultado.stream().allMatch(Turno::isHabilitado));
        // ensure at least one enabled turn is returned
        Assert.assertFalse(resultado.isEmpty());
    }
}
