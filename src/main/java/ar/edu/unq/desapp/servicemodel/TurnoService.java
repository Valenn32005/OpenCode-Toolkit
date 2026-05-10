package ar.edu.unq.desapp.servicemodel;

import ar.edu.unq.desapp.apidomain.model.Turno;
import ar.edu.unq.desapp.persistence.TurnoRepository;

import java.util.List;
import java.util.stream.Collectors;

public class TurnoService {

    private TurnoRepository turnoRepository;

    public TurnoService(TurnoRepository turnoRepository) {
        this.turnoRepository = turnoRepository;
    }

    public List<Turno> consultarDisponibles(String dia) {
        return turnoRepository.buscarPorDia(dia)
                .stream()
                .filter(Turno::isHabilitado)
                .collect(Collectors.toList());
    }
}