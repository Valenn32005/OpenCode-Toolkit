package ar.edu.fiuba.is1.labbdd.bdd;

import ar.edu.fiuba.is1.labbdd.service.TurnoService;
import io.cucumber.java.es.Cuando;
import io.cucumber.java.es.Dado;
import io.cucumber.java.es.Entonces;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

@SpringBootTest
public class TurnoSteps {

    @Autowired
    private TurnoService turnoService;

    private List<String> turnos;

    @Dado("que existen turnos disponibles para el día {string}")
    public void que_existen_turnos_para_el_dia(String dia) {
        // Precondición implícita: el servicio ya tiene los turnos simulados
        // No se necesita acción adicional
    }

    @Cuando("consulto la agenda de turnos")
    public void consulto_la_agenda_de_turnos() {
        this.turnos = turnoService.obtenerTurnosHabilitados("martes");
    }

    @Entonces("veo solo las franjas habilitadas")
    public void veo_solo_las_franjas_habilitadas() {
        assertThat(turnos).containsExactly("09:00", "10:00", "11:00");
    }
}
