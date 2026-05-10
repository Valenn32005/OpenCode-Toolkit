package ar.edu.fiuba.is1.labbdd.service;

import org.junit.jupiter.api.Test;
import java.util.List;
import static org.assertj.core.api.Assertions.assertThat;

class TurnoServiceTest {

    @Test
    void obtenerTurnosHabilitados_devuelveTurnosSoloParaDiaMartes() {
        TurnoService service = new TurnoService();
        List<String> turnos = service.obtenerTurnosHabilitados("martes");
        assertThat(turnos).containsExactly("09:00", "10:00", "11:00");
    }
}
