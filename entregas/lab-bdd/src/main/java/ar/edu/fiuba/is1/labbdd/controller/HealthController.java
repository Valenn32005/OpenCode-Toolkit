package ar.edu.fiuba.is1.labbdd.controller;

import ar.edu.fiuba.is1.labbdd.domain.HealthResponse;
import ar.edu.fiuba.is1.labbdd.service.HealthService;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/health")
public class HealthController {

    private final HealthService healthService;

    public HealthController(HealthService healthService) {
        this.healthService = healthService;
    }

    @GetMapping
    public HealthResponse health() {
        return healthService.health();
    }
}
