package ar.edu.unq.desapp.persistence.impl.memory;

import ar.edu.unq.desapp.apidomain.model.Turno;
import ar.edu.unq.desapp.persistence.TurnoRepository;

import java.util.Arrays;
import java.util.List;
import java.util.stream.Collectors;

public class TurnoRepositoryInMemory implements TurnoRepository {

    private List<Turno> turnos = Arrays.asList(
            new Turno("martes", "9-10hs", true),
            new Turno("martes", "10-11hs", false),
            new Turno("miercoles", "14-15hs", true),
            new Turno("jueves", "16-17hs", true)
    );

    @Override
    public List<Turno> buscarPorDia(String dia) {
        return turnos.stream()
                .filter(turno -> turno.getDia().equalsIgnoreCase(dia))
                .collect(Collectors.toList());
    }
}