package ar.edu.fiuba.is1.labbdd.service;

import ar.edu.fiuba.is1.labbdd.domain.HealthResponse;
import ar.edu.fiuba.is1.labbdd.repository.HealthRepository;
import org.springframework.stereotype.Service;

@Service
public class HealthService {

    private final HealthRepository healthRepository;

    public HealthService(HealthRepository healthRepository) {
        this.healthRepository = healthRepository;
    }

    public HealthResponse health() {
        HealthResponse response = healthRepository.current();
        if (response == null) {
            return new HealthResponse("error", "Servicio no disponible");
        }
        if (!"ok".equalsIgnoreCase(response.status())) {
            return new HealthResponse("error", "Servicio no disponible");
        }
        return response;
    }
}
