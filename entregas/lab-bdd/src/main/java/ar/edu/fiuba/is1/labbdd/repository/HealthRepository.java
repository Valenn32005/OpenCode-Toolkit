package ar.edu.fiuba.is1.labbdd.repository;

import ar.edu.fiuba.is1.labbdd.domain.HealthResponse;
import org.springframework.stereotype.Repository;

@Repository
public class HealthRepository {

    public HealthResponse current() {
        return new HealthResponse("ok", "Lab BDD listo");
    }
}
