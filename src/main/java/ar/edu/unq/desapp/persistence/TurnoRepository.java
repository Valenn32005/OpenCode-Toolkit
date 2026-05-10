package ar.edu.unq.desapp.persistence;

import ar.edu.unq.desapp.apidomain.model.Turno;

import java.util.List;

public interface TurnoRepository {
    List<Turno> buscarPorDia(String dia);
}