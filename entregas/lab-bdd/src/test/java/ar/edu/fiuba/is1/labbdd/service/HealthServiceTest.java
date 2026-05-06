package ar.edu.fiuba.is1.labbdd.service;

import static org.assertj.core.api.Assertions.assertThat;

import ar.edu.fiuba.is1.labbdd.domain.HealthResponse;
import ar.edu.fiuba.is1.labbdd.repository.HealthRepository;
import org.junit.jupiter.api.Test;

class HealthServiceTest {

    @Test
    void devuelve_error_cuando_el_repositorio_no_reporta_ok() {
        HealthRepository repository = new HealthRepository() {
            @Override
            public HealthResponse current() {
                return new HealthResponse("mantenimiento", "Fuera de servicio");
            }
        };

        HealthService service = new HealthService(repository);

        assertThat(service.health()).isEqualTo(new HealthResponse("error", "Servicio no disponible"));
    }
}
