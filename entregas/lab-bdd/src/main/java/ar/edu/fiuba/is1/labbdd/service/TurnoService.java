package ar.edu.fiuba.is1.labbdd.service;

import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class TurnoService {
    public List<String> obtenerTurnosHabilitados(String dia) {
        // Simulación mínima de turnos habilitados por día
        if ("martes".equalsIgnoreCase(dia)) {
            return List.of("09:00", "10:00", "11:00");
        }
        return List.of();
    }
}
